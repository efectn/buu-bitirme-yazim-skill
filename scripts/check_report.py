"""Run read-only preliminary checks on BUÜ project reports."""

import argparse
import re
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Optional
from xml.etree import ElementTree as ET
from zipfile import BadZipFile, ZipFile

WORD_NS = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
TWIPS_PER_INCH = 1440
CM_PER_INCH = 2.54
TOLERANCE_CM = 0.01
COMMON_DEPARTMENTS = ("computer", "environmental", "mechanical", "automotive", "textile")
DEPARTMENTS = COMMON_DEPARTMENTS + ("civil", "industrial", "electrical-electronics")
DEFAULT_MARGINS = dict(left=4, right=2, top=3, bottom=3)


def section_layout(department: str, section: ET.Element, number: int) -> Dict[str, dict]:
    size = {"w": 21, "h": 29.7}
    margins = DEFAULT_MARGINS
    if department == "civil":
        page = section.find(WORD_NS + "pgSz")
        margins = dict(left=4, right=2.5, top=2.5, bottom=2.5)
        if page is not None and page.get(WORD_NS + "orient") == "landscape":
            size = {"w": 29.7, "h": 21}
            margins = dict(left=2.5, right=2.5, top=4, bottom=2.5)
        elif number == 1:
            # The cover section of the official template uses zero margins.
            cover = section.find(WORD_NS + "pgMar")
            if cover is not None and all(cover.get(WORD_NS + key) == "0" for key in margins):
                margins = dict.fromkeys(margins, 0)
                print("Verify that the zero-margin section contains only the cover.")
    elif department == "electrical-electronics":
        margins = dict(left=3.5, right=1.5, top=2.5, bottom=2.5)
    return {"pgSz": size, "pgMar": margins}


# Match the literal headings in the Turkish writing guide.
FRONT_HEADINGS = ("ÖZET", "ABSTRACT", "İÇİNDEKİLER", "ŞEKİLLER DİZİNİ", "ÇİZELGELER DİZİNİ")
INTRODUCTION = "1. GİRİŞ"
APPENDICES = "6. EKLER"
BODY_HEADINGS = (
    INTRODUCTION,
    "2. KAYNAK ARAŞTIRMASI",
    "3. MATERYAL VE YÖNTEM",
    "4. ARAŞTIRMA SONUÇLARI",
    "5. TARTIŞMA",
    APPENDICES,
    "7. KAYNAKLAR",
    "8. TEŞEKKÜR",
    "9. ÖZGEÇMİŞ",
)
ROMAN_NUMERALS = (
    (1000, "m"), (900, "cm"), (500, "d"), (400, "cd"),
    (100, "c"), (90, "xc"), (50, "l"), (40, "xl"),
    (10, "x"), (9, "ix"), (5, "v"), (4, "iv"), (1, "i"),
)
Pages = List[List[str]]


def check_section_layout(section: ET.Element, number: int, department: str) -> None:
    for tag, dimensions in section_layout(department, section, number).items():
        element = section.find(WORD_NS + tag)
        for attribute, expected in dimensions.items():
            label = f"Section {number}, {tag}.{attribute}"
            value = element.get(WORD_NS + attribute) if element is not None else None
            if not value or not re.fullmatch(r"-?\d+", value):
                print(f"{label} could not be verified")
                continue
            actual = int(value) * CM_PER_INCH / TWIPS_PER_INCH
            if abs(actual - expected) > TOLERANCE_CM:
                print(f"{label} is {actual:.3f} cm, expected {expected} cm")


def check_docx(path: Path, department: str) -> None:
    with ZipFile(path) as archive:
        document = ET.fromstring(archive.read("word/document.xml"))

    # Exclude historical section properties stored by Word's change tracking.
    sections = document.findall(f".//{WORD_NS}p/{WORD_NS}pPr/{WORD_NS}sectPr")
    sections.extend(document.findall(f"{WORD_NS}body/{WORD_NS}sectPr"))
    print(f"DOCX sections: {len(sections)}")
    if not sections:
        print("No section measurements available")
    for number, section in enumerate(sections, start=1):
        check_section_layout(section, number, department)


def extract_pdf_pages(path: Path) -> Pages:
    command = ["pdftotext", "-layout", "-enc", "UTF-8", str(path.resolve()), "-"]
    try:
        text = subprocess.check_output(command, encoding="utf-8")
    except FileNotFoundError as error:
        raise OSError("Install Poppler and ensure pdftotext is on PATH.") from error

    # Remove only the trailing separator, preserving blank pages for numbering.
    pages = text.split("\f")
    if not pages[-1].strip():
        pages.pop()
    return [
        [" ".join(line.split()) for line in page.splitlines() if line.strip()]
        for page in pages
    ]


def check_covers(pages: Pages) -> None:
    for number, lines in enumerate(pages[:2], start=1):
        if lines and re.fullmatch(r"[ivxlcdm]+|\d+", lines[0]):
            print(f"1.2.4 Possible page number on cover, PDF page {number}")
    jury_fields = re.findall(r"Jüri\s+Üyesi", " ".join(pages[1]), re.IGNORECASE)
    if len(jury_fields) != 2:
        print("1.4.2 Expected two jury member fields on PDF page 2")


def check_headings(pages: Pages) -> Dict[str, int]:
    """Return the first physical PDF page for each detected heading, starting at 1."""
    locations = {}
    previous_page = 2
    for heading in FRONT_HEADINGS + BODY_HEADINGS:
        matches = [
            number for number, lines in enumerate(pages[2:], start=3)
            if heading in lines[:3]
        ]
        if not matches:
            qualifier = " (if applicable)" if heading == APPENDICES else ""
            print(f"1.3 / 1.4 Heading not found: {heading}{qualifier}")
            continue
        if len(matches) > 1 or matches[0] <= previous_page:
            print(f"1.3 Check order or duplicates: {heading}, PDF pages {matches}")
        previous_page = matches[0]
        locations[heading] = previous_page

    for number, heading in enumerate(FRONT_HEADINGS[:3], start=3):
        if locations.get(heading) != number:
            print(f"1.4 Expected {heading} on PDF page {number}")
    return locations


def to_roman(number: int) -> str:
    result = ""
    for value, symbol in ROMAN_NUMERALS:
        count, number = divmod(number, value)
        result += symbol * count
    return result


def check_page_numbers(pages: Pages, introduction_page: Optional[int]) -> None:
    if introduction_page is None:
        print("1.2.4 Cannot check the numbering transition without the introduction")
        return
    for number, lines in enumerate(pages[2:], start=3):
        if number < introduction_page:
            expected = to_roman(number - 1)  # The abstract starts at ii on PDF page 3.
        else:
            expected = str(number - introduction_page + 1)
        if not lines or lines[0] != expected:
            print(f"1.2.4 Expected {expected} on the first line of PDF page {number}")


def normalize_heading(text: str) -> str:
    return text.replace("İ", "i").replace("I", "ı").lower()


def check_department_pdf(pages: Pages, department: str) -> None:
    # Template cover sheets and optional lists make physical offsets unreliable.
    if department == "electrical-electronics":
        labels = ("Özet", "Summary", "İçindekiler", "Kaynakça", "Özgeçmiş")
        print("Check hidden chapter numbers and the 30–50 page range manually.")
    elif department == "civil":
        labels = ("İNTİHAL BEYANI", "İÇİNDEKİLER", "ÖZET", "SUMMARY", "KAYNAKLAR")
    else:
        labels = ("İÇİNDEKİLER", "KAYNAKÇA")

    headings = {normalize_heading(line) for page in pages for line in page}
    for label in labels:
        if normalize_heading(label) not in headings:
            print(f"Check heading manually: {label}")

    if department == "electrical-electronics":
        return
    expected_start = "iii" if department == "civil" else "ii"
    footers = [lines[-1] for lines in pages if lines]
    if expected_start not in footers:
        print(f"Check first visible Roman footer ({expected_start}) manually.")
    if "1" not in footers:
        print("Check the first body footer (1) manually.")


def check_pdf(path: Path, department: str) -> None:
    pages = extract_pdf_pages(path)
    print(f"PDF pages: {len(pages)}")
    if not any(pages[2:]):
        print("Insufficient pages or extractable text. Inspect the PDF visually.")
        return
    for number, lines in enumerate(pages, start=1):
        if not lines:
            print(f"PDF page {number} is blank or has no extractable text. Inspect visually.")
    if department not in COMMON_DEPARTMENTS:
        check_department_pdf(pages, department)
        return
    check_covers(pages)
    locations = check_headings(pages)
    check_page_numbers(pages, locations.get(INTRODUCTION))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--department", choices=DEPARTMENTS, required=True)
    parser.add_argument("files", type=Path, nargs="+", help="DOCX or PDF reports to check")
    checks = {".pdf": check_pdf, ".docx": check_docx}
    failed = False
    args = parser.parse_args()
    print(f"Department: {args.department}")
    if args.department == "electrical-electronics":
        print("BP Word template: written left margin is 3.5 cm, stored setting is 2.5 cm.")
    for path in args.files:
        check = checks.get(path.suffix.lower())
        if check is None or not path.is_file():
            parser.error(f"Expected an existing DOCX or PDF file: {path}")
        print(path)
        try:
            check(path, args.department)
        except (OSError, BadZipFile, KeyError, ET.ParseError, subprocess.CalledProcessError) as error:
            print(f"Could not read {path}: {error}", file=sys.stderr)
            failed = True
    if failed:
        return 1
    print("Preliminary checks complete. Review layout and remaining rules using the department checklist.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
