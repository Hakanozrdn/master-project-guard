## Proje güvenliği çalışma kuralı

Bu bölümü mevcut `AGENTS.md` veya `CLAUDE.md` dosyasına uygun bir yerde birleştir;
mevcut talimat dosyasını bütünüyle değiştirme.

Ana standart `AYAZ10_PROJE_GUVENLIGI.md` dosyasındadır; bu dosyayı proje içine aldığın
gerçek konuma göre yolu güncelle. Araç komutları için `scripts/security_model.py` ve
`scripts/validate_security_gate.py` dosyalarının belirtilen konumda bulunduğunu doğrula.

- Projenin güvenlikle ilişkili bir özelliğini eklerken veya yayına hazırlarken
  `.security/project.json` ve `.security/controls.json` kayıtlarını oku.
- `SEC-01`–`SEC-27` kontrollerini kapsamına göre değerlendir. Özellik yoksa
  gerekçeli ve kanıtlı `NOT_APPLICABLE` kullan; sessizce madde silme.
- Değişiklikten etkilenen önceki `PASS` kayıtlarını yeniden değerlendir.
  Geçmiş tarihteki kanıtı yeni değişikliğin doğrulaması olarak sunma.
- Yetki verilen yerel geliştirme ve test çalışmalarını tamamla. Üretim verisini
  değiştirme, anahtar iptal etme, yayınlama veya Git geçmişini yeniden yazma gibi
  ayrı etkileri olan işlemlerde mevcut görev yetkisini denetle.
- Gerçek test veya gerekçeli teknik inceleme kanıtı olmadan `PASS` yazma.
  `evidence.reference` bir dosya yolu, CI çalışması, değişiklik referansı veya
  başka doğrulanabilir kayıt olabilir; gerçek sırları ve kişisel verileri ekleme.
- Bir kontrolü `PASS` yaparken `rationale`, `evidence`, `tests`, `checked_at` ve
  `reviewer` alanlarını doldur. `NOT_APPLICABLE` için somut kapsam gerekçesi ve
  kanıt, inceleme tarihi ve inceleyen kaydı gereklidir.
- `NOT_REVIEWED`, `FAIL` veya `BLOCKED` kalan kontrol varken yayın hazır beyanı verme.
- `python3 scripts/validate_security_gate.py --project-root . --json` yalnızca
  kayıt tamlığını denetler. Uygulamayı taramaz, testleri çalıştırmaz ve kanıtın
  gerçeğe uygunluğunu doğrulamaz; bu işlerin sonucunu ayrıca değerlendir.
- Sonuçta düzeltilen bulguları, çalıştırılan testleri, kalan işleri ve kanıt
  sınırlarını `.security/REPORT.md` içinde açıkla.
