"""Regression tests for the bundled department profiles."""

import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch
from zipfile import ZipFile

from scripts import check_report as report

ROOT = Path(__file__).resolve().parents[1]


class ReportTests(unittest.TestCase):
    def scan_pdf(self, department, pages):
        output = io.StringIO()
        with patch.object(report, "extract_pdf_pages", return_value=pages), redirect_stdout(output):
            report.check_pdf(Path("test.pdf"), department)
        return output.getvalue()

    def test_common_reports(self):
        pages = [["Cover"], ["Jüri Üyesi", "Jüri Üyesi"]]
        pages.extend([report.to_roman(n), h] for n, h in enumerate(report.FRONT_HEADINGS, 2))
        pages.extend([str(n), h] for n, h in enumerate(report.BODY_HEADINGS, 1))
        for department in report.COMMON_DEPARTMENTS:
            with self.subTest(department=department):
                self.assertEqual(self.scan_pdf(department, pages), "PDF pages: 16\n")
        pages[7][0] = "2"
        self.assertIn("Expected 1 on the first line", self.scan_pdf("computer", pages))

    def test_civil_footers(self):
        pages = [["Cover"], ["Onay", "iii"], ["İNTİHAL BEYANI", "iv"], ["İÇİNDEKİLER", "v"],
                 ["ÖZET", "vi"], ["SUMMARY", "vii"], ["GİRİŞ", "1"], ["KAYNAKLAR", "2"]]
        self.assertEqual(self.scan_pdf("civil", pages), "PDF pages: 8\n")
        pages[1].pop()
        self.assertIn("footer (iii)", self.scan_pdf("civil", pages))

    def test_industrial_footers(self):
        pages = [["Cover"], ["Title"], ["ÖZET", "ii"], ["İÇİNDEKİLER", "iii"],
                 ["GİRİŞ", "1"], ["KAYNAKÇA", "2"]]
        self.assertEqual(self.scan_pdf("industrial", pages), "PDF pages: 6\n")
        pages[4].pop()
        self.assertIn("footer (1)", self.scan_pdf("industrial", pages))

    def test_bp_hidden_numbers(self):
        pages = [["Cover"], ["ÖZET"], ["SUMMARY"], ["İÇİNDEKİLER"], ["KAYNAKÇA"], ["ÖZGEÇMİŞ"]]
        result = self.scan_pdf("electrical-electronics", pages)
        self.assertNotIn("Check heading", result)
        self.assertNotIn("1.2.4", result)
        self.assertNotIn("footer", result)

    def test_official_templates(self):
        for department, filename, expected_warnings in [
            ("civil", "template-2025.docx", 0),
            ("electrical-electronics", "template.docx", 15),
        ]:
            with self.subTest(department=department), redirect_stdout(io.StringIO()) as output:
                report.check_docx(ROOT / "references" / department / filename, department)
                result = output.getvalue()
                self.assertNotIn("could not be verified", result)
                self.assertEqual(result.count("expected"), expected_warnings)
                self.assertEqual(result.count("expected 3.5 cm"), expected_warnings)

    def test_docx_ignores_tracked_section_changes(self):
        xml = """<?xml version="1.0" encoding="UTF-8"?>
        <w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
          <w:body>
            <w:p>
              <w:pPr>
                <w:pPrChange w:id="1" w:author="Test">
                  <w:pPr>
                    <w:sectPr>
                      <w:pgSz w:w="11906" w:h="16838"/>
                      <w:pgMar w:left="1000" w:right="1000" w:top="1000" w:bottom="1000"/>
                    </w:sectPr>
                  </w:pPr>
                </w:pPrChange>
              </w:pPr>
            </w:p>
            <w:sectPr>
              <w:pgSz w:w="11906" w:h="16838"/>
              <w:pgMar w:left="2268" w:right="1134" w:top="1701" w:bottom="1701"/>
              <w:sectPrChange w:id="2" w:author="Test">
                <w:sectPr>
                  <w:pgSz w:w="11906" w:h="16838"/>
                  <w:pgMar w:left="1000" w:right="1000" w:top="1000" w:bottom="1000"/>
                </w:sectPr>
              </w:sectPrChange>
            </w:sectPr>
          </w:body>
        </w:document>"""
        with tempfile.TemporaryDirectory() as tmp:
            docx_path = Path(tmp) / "tracked.docx"
            with ZipFile(docx_path, "w") as archive:
                archive.writestr("word/document.xml", xml)
            output = io.StringIO()
            with redirect_stdout(output):
                report.check_docx(docx_path, "computer")
        self.assertEqual(output.getvalue(), "DOCX sections: 1\n")
