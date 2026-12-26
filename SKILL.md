---
name: buu-bitirme-yazim
description: Bursa Uludağ Üniversitesi (BUÜ) Mühendislik Fakültesinin sekiz bölümünde bitirme projesi, BST ve ilgili tasarım raporlarını bölüm kılavuzuna göre planla, yaz, düzenle veya denetle. DOCX, PDF, kapak, dizin, şekil, çizelge, atıf ve kaynakça için kullan.
---

# BUÜ bitirme projesi

## Önce bölümü belirle

Rapor çalışmasına başlamadan önce kullanıcının bu rapor için belirttiği bölümü kullan. Aynı konuşmada verilmiş bilgiyi tekrar sorma. Bölüm belirtilmemişse **önce sor ve yanıtı bekle**. Dosya adından, konudan, örnek kapaktan veya kullanılan dilden bölüm seçme. Seçim aracı varsa kullan, yoksa sohbetten sor.

> Raporu hangi mühendislik bölümü için hazırlıyorsunuz? Bilgisayar, Çevre, Elektrik-Elektronik, Endüstri, İnşaat, Makine, Otomotiv veya Tekstil?

Çelişki varsa hangi bölümün esas alınacağını netleştir. Listede olmayan bölüme otomatik olarak ortak kuralları uygulama, ilgili kılavuzu iste. Kullanıcı açıkça yalnız ortak kılavuzu istiyorsa onu kullan. Genel bilgi ve kılavuz karşılaştırması için seçim gerekmez.

## Kontrol listesini seç

Yollar bu SKILL.md dosyasına göredir. Önce tablodan ilgili `checklist.md` dosyasını oku. Planlama, yazım, düzeltme ve tam denetimde kuralları bu listeden uygula. Listeyi atlayıp kuralları PDF’den yeniden çıkarma. Elektrik-Elektronik PDF düzeni seçildiyse o listenin yönlendirdiği ortak Markdown maddelerini de kullan. Ders veya dönem farklı bir şablon gerektiriyorsa belirsizliği kullanıcıyla gider. Kullanıcının belirttiği resmî sürüme öncelik ver, farkları kaydet. Eski öğrenci raporundan kural çıkarma.

| Bölüm | Betik kodu | Kontrol listesi ve kaynak |
| --- | --- | --- |
| Bilgisayar | `computer` | [Ortak liste](references/common/checklist.md) |
| Çevre | `environmental` | [Ortak liste](references/common/checklist.md) |
| Makine | `mechanical` | [Ortak liste ve ders notları](references/common/checklist.md) |
| Otomotiv | `automotive` | [Ortak liste ve kapak notu](references/common/checklist.md) |
| Tekstil | `textile` | [Ortak liste](references/common/checklist.md) |
| İnşaat | `civil` | [2025 kılavuzu ve şablonu](references/civil/checklist.md) |
| Endüstri | `industrial` | [2026–2027 BST](references/industrial/checklist.md) |
| Elektrik-Elektronik | `electrical-electronics` | [BP Word şablonu veya ayrı PDF](references/electrical-electronics/checklist.md) |

Ortak liste Ocak 2016 sürümünü kapsar. Diğer üç bölümde bu listeyi kendiliğinden ekleme. Ortak dış kapakta solda [üniversite](assets/universite.png), sağda [fakülte](assets/fakulte.png) logosunu oranlarını koruyarak kullan. Ayrı şablonlarda ilgili kapak düzenini koru.

## Kaynak dosyalarını ne zaman kullanmalı?

- Rutin işlemlerde paketteki kılavuz PDF’lerini, örnek DOCX’leri ve dış bağlantıları açma. Listedeki sayfa ve madde numaraları bulguya dayanak göstermek içindir. Yalnız listeyi kullandıysan asıl belgeyi ayrıca doğruladığını söyleme.
- Kullanıcı kaynak doğrulaması isterse, başka bir sürüm verirse veya liste somut bir soruyu yanıtlamıyorsa yalnız ilgili sayfaya ya da şablon alanına bak. Tam kaynak karşılaştırmasını yalnız bu kapsam istendiğinde yap. Çelişki varsa kaynağı ve farkı bildir.
- Resmî Word şablonundan belge üretirken şablonun kopyasını kullan. Birebir yerleşim veya sabit beyan metni gerekiyorsa ilgili örneği aç. Şablondaki eğitim alıştırmalarını rapora ekleme.
- Bu sınırlama kullanıcının raporunu kapsamaz. İstenen denetim için öğrenci belgesini ve üretilen çıktıyı incele.

## Çalışma ve denetim

1. Seçilen bölüm, belge sürümü ve kapsamı belirt. Denetimde dosyayı değiştirme. Yazım ve düzeltmede özgün rapor ve şablonu koruyup kopyada çalış. Kimlik, imza, onay, deney, kaynak veya sonuç uydurma.
2. Tam denetimde öğrenci raporunu seçili listedeki her alt koşula göre değerlendir. Sınırlı değişiklikte etkilenen sayfa akışını, atıfları, numaraları ve dizinleri de denetle. Örnekleri, önerileri ve dönemsel teslim koşullarını zorunlu yazım kurallarından ayır.
3. DOCX için stil kalıtımı, doğrudan biçimlendirme, bölüm sonları, sayfa alanları, başlık düzeyleri ve otomatik dizinleri incele. Üretimde alanları güncelle ve yeniden sayfala. Aynı sürümün PDF çıktısıyla karşılaştır.
4. İsteğe bağlı ön tarama için seçilen kodu ve gerçek yolları kullan. Rapor yolunu kullanıcı çalışma dizinine göre çöz. Tek dosya da kabul edilir.

   ```sh
   python3 "<skill-dizini>/scripts/check_report.py" --department civil "<rapor.docx>" "<rapor.pdf>"
   ```

   Python 3.8+, betik veya PDF için Poppler (pdftotext) yoksa erişebildiğin dosyalarla elle devam et. Farklı bir kılavuz uygulanıyorsa uyuşmayan betik kontrollerini atla. Uyarıları öğrenci raporunda doğrula. Betik kontrol listesinin yerini tutmaz.
5. Öğrencinin PDF raporunda her sayfayı görsel olarak taşma, boşluk, başlık ayrılması, okunaklılık ve numara açısından incele. Metin çıkarımı görsel uygunluğu kanıtlamaz. Baskıyı görmeden fiziksel koşulları onaylama.
6. Sonuçta kaynak madde ve sayfasını (Word için başlık veya alanı), rapordaki konumu, bulguyu ve düzeltmeyi ver. Her koşulu **uygun**, **aykırı**, **kullanıcı tercihiyle sapma**, **uygulanamaz** veya **doğrulanamadı** olarak değerlendir. Uygun maddeleri kodlarıyla gruplayabilirsin. Bilinçli istisnaları ve doğrulanamayan kontrolleri açıkla.
