<p align="center">
  <img src="assets/universite.png" width="92" alt="Bursa Uludağ Üniversitesi">
  &nbsp;&nbsp;&nbsp;
  <img src="assets/fakulte.png" width="92" alt="Mühendislik Fakültesi">
</p>

# BUÜ Bitirme Projesi Yazım Skill'i

**buu-bitirme-yazim**, Bursa Uludağ Üniversitesi Mühendislik Fakültesi bitirme raporlarını planlamak, yazmak ve denetlemek için hazırlanmış bir [Agent Skill](https://agentskills.io/specification) paketidir. Tasarım derslerinde aynı kılavuz kullanılıyorsa bu raporları da inceleyebilir.

Paket, **Mühendislik Fakültesinin sekiz bölümünü** kapsar. Kurallar [fakültenin Ocak 2016 yazım ilkelerinden](references/common/guide-2016.pdf), bölüm kılavuzlarından ve Word şablonlarından derlendi. Bu bağımsız projenin üniversiteyle resmî bir bağı yoktur.

**Bölümü belirtmezseniz skill önce hangi bölüm için çalıştığınızı sorar ve yanıtınızı bekler.** Aynı rapor için verdiğiniz yanıtı sonraki isteklerde kullanır. Ders veya dönem şablonu değiştiriyorsa onu da netleştirir.

## Bölümler ve resmî kaynaklar

| Bölüm | Betik kodu | Paketteki kontrol listesi | Üniversitenin kaynağı |
| --- | --- | --- | --- |
| Bilgisayar | `computer` | [Ortak](references/common/checklist.md) | [Yazım ilkeleri](https://uludag.edu.tr/dosyalar/bm/BitirmeProjesi/02_bitirme_yazim_ilkeleri.pdf) |
| Çevre | `environmental` | [Ortak](references/common/checklist.md) | [Yazım ilkeleri](https://www.uludag.edu.tr/dosyalar/cevre/Bitirme%20Projesi%20Yaz%C4%B1m%20%C4%B0lkeleri.pdf) |
| Elektrik-Elektronik | `electrical-electronics` | [BP raporu](references/electrical-electronics/checklist.md) | [Proje dersleri](https://www.uludag.edu.tr/eem/proje-dersleri-19676) · [Word](https://uludag.edu.tr/dosyalar/eem/Dosyalar/2023_2024_Guz/eem_bp.docx) · [PDF](https://www.uludag.edu.tr/dosyalar/eem/Sabit%20Dosyalar/Tasar%C4%B1m%20ve%20Proje%20Dersleri/bitirme_yazim_k%C4%B1lavuzu.pdf) |
| Endüstri | `industrial` | [BST](references/industrial/checklist.md) | [2026–2027 öğrenci kılavuzu](https://uludag.edu.tr/dosyalar/endustri/egitim/bst_ogrenci_kilavuzu_2026_2027_ver_2026_10_15.pdf) |
| İnşaat | `civil` | [2025 formatı](references/civil/checklist.md) | [Kılavuz, şablon ve video](https://uludag.edu.tr/insaat/tasarim-projesi-bitirme-projesi-78389) |
| Makine | `mechanical` | [Ortak](references/common/checklist.md) | [Fakülte kurallarına yönlendiren duyuru](https://uludag.edu.tr/makine/25-26-guz-bitirme-odevi-juri-gruplari-91765) |
| Otomotiv | `automotive` | [Ortak ve ders adı](references/common/checklist.md) | [Proje I, II ve bitirme](https://uludag.edu.tr/otomuh/proje-i-proje-ii-ve-bitirme-odevleri-yazim-kilavuzu-23428) |
| Tekstil | `textile` | [Ortak](references/common/checklist.md) | [TEK4002 yazım ilkeleri](https://uludag.edu.tr/dosyalar/tekstil/Index_Files/20230222_tek4002_bitirme_projesi_yazim_kurallari.pdf) |

## Kontrol listeleri nasıl kullanılır?

Bölüm seçildikten sonra skill ilgili Markdown kontrol listesini okur ve öğrenci raporunu bu maddelerle karşılaştırır. Tam denetim de bu şekilde yürür. Paket içindeki kılavuz PDF’lerini her kullanımda yeniden okuması gerekmez. Kaynak doğrulaması, belirsiz bir madde veya farklı sürüm söz konusuysa ilgili bölüme başvurur. Resmî şablonla belge üretirken Word dosyasının kopyasını kullanır.

## Neler yapar?

- Dış ve iç kapağı, özetleri, bölüm sırasını, sayfa numaralarını ve dizinleri inceler.
- Şekil, çizelge ve denklem numaralarını kontrol eder. Metindeki atıflarla kaynakçayı karşılaştırır.
- İlgili kontrol listesindeki bulguları kılavuz maddesi, rapordaki konum ve düzeltme önerisiyle sunar. Denetim sırasında özgün raporu korur.

## Kurulum

### Tek komutla hızlı kurulum (`npx skills`)

Node.js yüklüyse [skills](https://skills.sh) aracıyla sisteminizdeki ajanları (**Antigravity, Claude Code, OpenCode, Gemini CLI, Codex** vb.) otomatik algılatıp hedef klasör adını (`buu-bitirme-yazim`) kendisi ayarlayacak şekilde tek komutla kurabilirsiniz:

```sh
# Tüm projelerde kullanmak için (kullanıcı bazında)
npx skills add efectn/buu-bitirme-yazim-skill -g

# Yalnız bulunduğunuz rapor projesine kurmak için
npx skills add efectn/buu-bitirme-yazim-skill
```

Güncellemek için `npx skills update` çalıştırabilirsiniz.

### Git ile ortak kurulum (tüm projeler için)

> **Önemli klasör adı notu:** Elle (Git veya ZIP ile) kurarken hedef klasör adı, depo adı `buu-bitirme-yazim-skill` olsa bile [SKILL.md](SKILL.md) içindeki `name` alanıyla birebir eşleşecek şekilde **`buu-bitirme-yazim`** olmalıdır. OpenCode ve `agentskills.io` standardını katı uygulayan araçlar klasör adı eşleşmezse skill'i yüklemez.

`~/.agents/skills/` dizinini **Antigravity, OpenCode, Gemini CLI ve Codex** ortak tarar. Rapor klasörünüzde iç içe Git deposu oluşturmamak için kullanıcı hesabınıza tek kurulum yapabilirsiniz:

```sh
git clone https://github.com/efectn/buu-bitirme-yazim-skill.git ~/.agents/skills/buu-bitirme-yazim
```

**Claude Code** aynı makinede kullanılıyorsa ortak kurulumu sembolik bağla paylaşabilir veya doğrudan kendi dizinine klonlayabilirsiniz (OpenCode `~/.claude/skills/` dizinini de otomatik tarar):

```sh
mkdir -p ~/.claude/skills && ln -s ~/.agents/skills/buu-bitirme-yazim ~/.claude/skills/buu-bitirme-yazim
```

### Git ile proje bazında

Yalnızca tek bir rapor projesine kurmak için proje kök dizininde aracınıza uygun komutu çalıştırın.

**Antigravity, OpenCode, Gemini CLI ve Codex** aynı proje kurulumunu paylaşır:

```sh
git clone https://github.com/efectn/buu-bitirme-yazim-skill.git .agents/skills/buu-bitirme-yazim
```

**Claude Code** (ve `.claude/skills/` dizinini de tarayan **OpenCode**) için:

```sh
git clone https://github.com/efectn/buu-bitirme-yazim-skill.git .claude/skills/buu-bitirme-yazim
```

Aracı yeniden açın veya oturumu yenileyin. Güncellemek için kurduğunuz dizinde `git pull --ff-only` çalıştırın.

### ZIP ile veya araca özel dizinlere kurulum

1. GitHub'da **Code → Download ZIP** seçeneğiyle paketi indirin ve açın.
2. ZIP'ten çıkan `buu-bitirme-yazim-skill-main` klasörünün adını **`buu-bitirme-yazim`** yapın. `assets/`, `references/`, `scripts/` ve `agents/` klasörlerini içinde bırakın.
3. Bu klasörü tablodaki hedeflerden birinin içine taşıyın. Eksik dizinleri oluşturun. `~` kullanıcı ana dizinidir (Windows'ta `%USERPROFILE%`).
4. Yeni oturum açın. Örneğin proje kurulumunda dosyanın yolu `.agents/skills/buu-bitirme-yazim/SKILL.md` olmalıdır.

| Araç ve resmî kurulum belgesi | Projede | Kullanıcı hesabında |
| --- | --- | --- |
| [Antigravity](https://antigravity.google/docs/skills/) | `.agents/skills/` | `~/.agents/skills/` veya `~/.gemini/config/skills/` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/` | `~/.claude/skills/` |
| [OpenCode](https://opencode.ai/docs/skills/) | `.agents/skills/`, `.opencode/skills/` veya `.claude/skills/` | `~/.agents/skills/`, `~/.config/opencode/skills/` veya `~/.claude/skills/` |
| [Gemini CLI](https://geminicli.com/docs/cli/using-agent-skills/) | `.agents/skills/` | `~/.agents/skills/` veya `~/.gemini/skills/` |
| [Codex](https://developers.openai.com/codex/skills/) | `.agents/skills/` | `~/.agents/skills/` |

Tüm araçlar aynı [SKILL.md](SKILL.md) talimatlarını kullanır; [agents/openai.yaml](agents/openai.yaml) yalnızca Codex arayüzüne ek bilgi sağlar ve diğer araçlarca yok sayılır. Otomatik skill keşfi olmayan bir ortamda SKILL.md, ilgili kontrol listesi, kılavuz ve raporu birlikte paylaşın. Kapak hazırlatacaksanız PNG dosyalarını da ekleyin.

## Kullanım

Antigravity, Claude Code ve OpenCode'da `/buu-bitirme-yazim`, Codex'te `$buu-bitirme-yazim` ile doğrudan çağırabilir veya tüm araçlarda doğal dille istek yazarak otomatik devreye girmesini sağlayabilirsiniz. Gemini CLI'da `/skills list` ile kurulumu kontrol edebilirsiniz. Doğal dilde örnek istekler aşağıda.

> buu-bitirme-yazim kullanarak rapor.docx ve rapor.pdf dosyalarını değiştirmeden denetle. Her bulgu için kılavuz maddesini, rapor sayfasını ve önerdiğin düzeltmeyi yaz.

> Bilgisayar Mühendisliği için Ek 1 ve Ek 2'ye göre kapakları ayrı bir DOCX dosyasında hazırla. Eksik danışman ve jüri bilgilerini boş bırak.

> İnşaat Mühendisliği raporumdaki iki özeti ve sayfa numaralarını 2025 şablonuna göre denetle.

> Endüstri Mühendisliği BST raporum için 2026–2027 kılavuzuna göre bölüm planı çıkar.

> Elektrik-Elektronik bitirme final raporumu BP Word şablonuna göre incele.

> Sadece şekil ve çizelge başlıklarını, metindeki ilk atıfları ve dizinlerdeki sayfa numaralarını karşılaştır.

## İsteğe bağlı yerel ön tarama

[check_report.py](scripts/check_report.py) için Python 3.8+ yeterlidir. PDF metni için ayrıca Poppler paketindeki `pdftotext` gerekir. Ekleri görsele dönüştürmek için aynı paketteki `pdftoppm` kullanılabilir. Python için ek paket gerekmez.

- Ubuntu / Debian — `sudo apt install python3 poppler-utils`
- macOS / Homebrew — `brew install python poppler`
- Windows — Python ve Poppler kurulumundan sonra `py -3 --version` ve `pdftotext -v` komutlarını kontrol edin. Aşağıdaki komutta `python3` yerine `py -3` kullanın.

Skill'i Python kurmadan da kullanabilirsiniz. Betiği doğrudan çalıştırırken tablodaki bölüm kodunu `--department` ile vermeniz gerekir. Paket kökünde çalıştırılabilecek örnekler aşağıda.

```sh
python3 scripts/check_report.py --department civil "rapor.docx"
python3 scripts/check_report.py --department industrial "rapor.pdf"
python3 scripts/check_report.py --department computer "/path/to/rapor.docx" "/path/to/rapor.pdf"
```

Betik dosyaları değiştirmez. DOCX sayfa ölçülerini ve kenar boşluklarını seçilen bölüme göre inceler. Ortak PDF düzeninde başlık sırası, jüri alanları ve numara geçişini tarar. İnşaat ve Endüstride bazı başlıkları ve alt satırlarda ilk görünür numaraları, Elektrik-Elektronikte BP şablonunun bazı başlıklarını arar. Taranmış belgelerde metin çıkarımı yetersiz kalabilir. Çıkış kodu 0 yalnızca işlemin tamamlandığını gösterir. Görsel yerleşimi, atıfları ve baskı koşullarını ayrıca kontrol edin.

## Paketle gelen belgeler ve sürüm farkları

- **Ortak kılavuz** — Bilgisayar, Çevre, Otomotiv ve Tekstil PDF’leri [2016 belgesiyle](references/common/guide-2016.pdf) birebir aynı olduğundan tek kopya tutulur. Makine için bölümün fakülte kurallarına yönlendiren duyurusu esas alınır.
- **İnşaat** — [2025 PDF](references/civil/guide-2025.pdf) ve [Word şablonu](references/civil/template-2025.docx) birlikte kullanılır. İlk görünür numara onay sayfasında iii, özetler 300–750 kelimedir.
- **Endüstri** — [2026–2027 BST kılavuzunda](references/industrial/bst-2026-2027.pdf) rapor bölümleri, başlık sayfası ve kapak Ek 1–3’te yer alır. Ek 1’deki bölüm yapısı öneridir.
- **Elektrik-Elektronik** — Bitirme finalinde [BP Word şablonu](references/electrical-electronics/template.docx) esas alınır. Şablon metni solda 3,5 cm isterken kayıtlı ayar 2,5 cm’dir. Betik yazılı ölçüyü kullanır. [Ayrı PDF kılavuzu](references/electrical-electronics/guide.pdf) istendiğinde skill listedeki PDF kurallarını izler ve BP şablonuna özgü betik kontrollerini atlar.

Teslimden önce bölümünüzün dönem duyurusunu kontrol edin. Farklı bir sürüm gerekiyorsa belgeyi sohbete ekleyip hangi sürümün uygulanacağını belirtin.

Ortak dış kapakta solda [üniversite logosu](https://uludag.edu.tr/dosyalar/anasayfa/50_yil_logolar/buu_logo_uludag_png.png), sağda [Mühendislik Fakültesi logosu](https://www.uludag.edu.tr/dosyalar/anasayfa/Logolar2025/Png/MuhendislikFakultesi.png) kullanılır. Bu PNG'ler 2016 örneğindeki eski amblemlerin yerine geçer. Kaynak PDF korunmuştur.

## Lisans

Bu projedeki skill talimatları, kontrol listeleri ve betikler [WTFPL](LICENSE) kapsamındadır. Paketle birlikte sunulan resmî yazım kılavuzları, Word şablonları ve kurumsal logolar Bursa Uludağ Üniversitesine aittir.
