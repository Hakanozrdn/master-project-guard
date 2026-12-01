# Master Project Guard

**Geliştirme ekipleri ve kodlama ajanları için yapılandırılmış uygulama güvenliği inceleme çerçevesi.**

[English](README.md) · [Güvenlik standardı](docs/SECURITY_STANDARD.tr.md) · [Kurulum](docs/INSTALLATION.md) · [Doğrulama](docs/VERIFICATION.md)

Master Project Guard; uygulama güvenliği çalışmalarını **27 kontrol**, uygulama adımları, kabul ölçütleri ve kanıt kayıtları etrafında düzenler. Yeni projelerde, mevcut uygulama incelemelerinde, kapsam içindeki düzeltmelerde ve yayın değerlendirmesinde kullanılabilir.

Taşınabilir skill; kodlama ajanlarına projeyi tanıma, inceleme, düzeltme, test ve raporlama adımlarında yol gösterir. Python yardımcıları inceleme kayıtlarını başlatır ve tamamlanma durumlarını doğrular.

## Kimler için?

Geliştiriciler, teknik liderler, incelemeyi yürüten uzmanlar ve kodlama ajanlarıyla çalışan ekipler için hazırlanmıştır. Çalışma düzeni gerçek mimariye, yetkilere ve test ortamına uyarlanır. PHP/MySQL, web API, mobil uygulama sunucusu ve statik site profilleri bulunur; yerel ağ kurulumunda ilgili mimari profili kullanılır.

## Neleri inceler ve kontrol eder?

Tablo; kod, yapılandırma ve davranış incelemesi yapan geliştiricinin veya ajanın **kontrol kapsamını** gösterir. Komut satırı yardımcıları bu uygulama testlerini çalıştırmaz. Kabul ölçütleri ve kaynaklar [güvenlik standardında](docs/SECURITY_STANDARD.tr.md) bulunur.

| Kontrol | Alan | İncelenen kapsam |
|---|---|---|
| SEC-01 | Kimlik doğrulama | Korumalı işlemler, geçersiz veya süresi dolmuş oturumlar, giriş, çıkış ve hesap kurtarma. |
| SEC-02 | API sırları | Gizli ve yayımlanabilir anahtar ayrımı, istemci paketleri, sunucu kullanımı ve sağlayıcı kısıtları. |
| SEC-03 | Veriye erişim | Veritabanı yetkileri, kayıt sahipliği, kurum/tenant ayrımı ve farklı kullanıcılarla erişim. |
| SEC-04 | HTTPS | TLS ayarları, güvensiz uç noktalar, proxy güveni ve istemcide sertifika doğrulama. |
| SEC-05 | Parola saklama | Uygun parola hash algoritması, salt, doğrulama ve parametre güncellemeleri. |
| SEC-06 | Girdi doğrulama | Sunucuda tür, aralık, uzunluk, iş kuralı ve değiştirilebilecek alanların sınırlandırılması. |
| SEC-07 | XSS koruması | Çıktının kullanıldığı bağlam, güvensiz gösterim, HTML temizleme ve tarayıcı davranışı. |
| SEC-08 | Güvenlik kayıtları | Önemli olaylar, log erişimi, hassas veri dışlama, izleme ve uyarıların ulaşması. |
| SEC-09 | Yönetici erişimi | Yönetim sayfaları, API'ler, görevler ve dışa aktarma işlemlerinde sunucu yetkisi. |
| SEC-10 | SQL sorguları | Parametre bağlama ve dinamik sorgu yapısı için izinli seçenekler. |
| SEC-11 | Ortam yapılandırması | İstemci/sunucu ayrımı, build çıktısı, gerekli sırlar ve açıkta kalan ayarlar. |
| SEC-12 | İstek sınırları | Uç noktaya uygun limitler, kaynak maliyeti, dağıtık sayaçlar ve sınır sonrası açılma. |
| SEC-13 | CORS | İzinli origin'ler, kimlik bilgisi taşıma, preflight yanıtları ve tarayıcı erişim kuralları. |
| SEC-14 | Güvenlik başlıkları | Uygun HTTP başlıkları, içerik güvenlik politikası, taşıma politikası ve uyumluluk. |
| SEC-15 | Oturum çerezleri | Çerez nitelikleri, kapsam, yaşam süresi, yenileme ve geçersiz kılma. |
| SEC-16 | CSRF | Kimliğin otomatik taşındığı, durum değiştiren işlemlerde istek sahteciliği koruması. |
| SEC-17 | Parola sıfırlama | Token gizliliği, sona erme, tek kullanım ve hesap varlığının ifşa edilmemesi. |
| SEC-18 | Dosya yükleme | Tür, içerik, boyut, saklama yeri, çalıştırma kısıtları ve indirme yetkisi. |
| SEC-19 | Ödemeler | Sunucuda fiyat, ödeme durumu, webhook imzası, tazelik ve tekrar işlemeyi önleme. |
| SEC-20 | Üretim hataları | Debug ayarları, dışarıya verilen hata ayrıntıları ve korunan iç tanılama kayıtları. |
| SEC-21 | Açığı olan bağımlılıklar | Bağımlılık envanteri, güvenlik duyuruları, uygun güncellemeler ve regresyon testleri. |
| SEC-22 | Kullanılmayan bağımlılıklar | Kaldırma gerekçesi ve derleme/çalışma davranışının korunması. |
| SEC-23 | Açık dosyalar | Yapılandırma, depo bilgileri, yedek, log ve diğer hassas dosyalara dış erişim. |
| SEC-24 | Git geçmişindeki sırlar | Mevcut Git geçmişinde yetkili tarama ve bulguların ele alınması. |
| SEC-25 | Anahtar yenileme | Sızıntı sonrası iptal, değiştirme, bağımlı yapılandırmalar ve sonuç doğrulaması. |
| SEC-26 | Bütüncül inceleme | Bileşenler, güven sınırları, yetkiler ve çözülmemiş riskler arasındaki kapsam. |
| SEC-27 | Test ve rapor | Olumsuz senaryolar, normal kullanıcı akışları, tekrar test, kanıtlar ve kalan işler. |

## Bileşenler nasıl çalışır?

| Bileşen | Görevi |
|---|---|
| Güvenlik standardı | İnceleme işlerini, kabul ölçütlerini ve beklenen kanıtları tanımlar. |
| Taşınabilir skill | Yetkili inceleme, uygulama, test ve raporlama çalışmalarına yol gösterir. |
| Kayıt başlatıcı | Proje bilgisi, incelenmemiş 27 kontrol ve rapor şablonu oluşturur. |
| Kayıt doğrulayıcı | Şemayı, kimlikleri, durumları ve gerekli alanları denetler. |
| Şablonlar ve testler | Entegrasyon örnekleri sunar ve yardımcıların davranışını sınar. |

Doğrulayıcı kayıtları denetler. Kodu taramaz, uygulamaya bağlanmaz, kayıtlı testleri çalıştırmaz, kanıt bağlantılarını açmaz ve kanıtın doğruluğunu ispatlamaz. Başarılı kayıt sonucu, güvenlik sertifikası veya uygulamada hiç açık bulunmadığı garantisi değildir.

## Hızlı başlangıç

**Gereksinimler:** Python 3.10+, mevcut hedef proje klasörü ve bu repo. Üçüncü taraf Python paketi gerekmez. Windows'ta kuruluma göre `py -3` veya `python` kullan. Komutları repo klasöründe çalıştır; örnek yol ve proje adını değiştir.

### 1. Kayıtları önizle

```bash
python3 scripts/init_project_security.py --project-root "/mevcut/proje" --profile web-api --project-name "Örnek Uygulama"
```

Varsayılan komut dosya yazmaz. Devam etmeden önce hedefi ve seçilen profili kontrol et.

### 2. Kayıtları oluştur

```bash
python3 scripts/init_project_security.py --project-root "/mevcut/proje" --profile web-api --project-name "Örnek Uygulama" --apply
```

Hedef proje içinde `.security/project.json`, `.security/controls.json` ve `.security/REPORT.md` oluşturulur. 27 kontrolün tamamı `NOT_REVIEWED` başlar. Başlatıcı mevcut `.security` klasörünün üzerine yazmayı reddeder; uygulama kodunu veya mevcut proje talimatlarını değiştirmez.

### 3. İncele, düzelt ve doğrula

Projeyi incele, yetki kapsamındaki değişiklikleri yap ve hem reddedilmesi gereken istekleri hem de normal kullanıcı akışlarını test et. İlgili sürümü, ortamı, inceleyeni, zamanı ve kanıtları kaydet. Ardından:

```bash
python3 scripts/validate_security_gate.py --project-root "/mevcut/proje" --json
```

| Çıkış kodu | Kayıt kapısı | Anlamı |
|---|---|---|
| `0` | `PASS` | Bütün kayıtlar biçim ve tamamlanma koşullarını karşılıyor. |
| `1` | `BLOCKED` | Geçerli kayıtlar içinde henüz çözülmemiş kontroller var. |
| `2` | `INVALID` | Girdi, dosya yolu veya kayıt yapısı geçersiz. |

Yeni proje, inceleme tamamlanana kadar `1` döndürür. Hataları ve açık kontrolleri gerçek kanıtlarla çöz.

## Desteklenen proje profilleri

| Profil | Hedef bağlam |
|---|---|
| `php-mysql` | Sunucuda sayfa veya API sunan PHP/MySQL uygulamaları. |
| `web-api` | HTTP API kullanan web uygulamaları ve servisler. |
| `mobile-api` | Mobil uygulamalar ve bunlara hizmet veren sunucular. |
| `static-site` | Statik yayın, build ayarları, bağımlılıklar ve bağlı hizmetler. |

Profiller bağlam sağlar; hiçbir kontrolü otomatik olarak geçirmez veya kapsam dışında bırakmaz. Eksik özellikleri ve yerel ağ varsayımlarını belgele.

## Kontrol durumları ve kanıt

| Durum | Anlamı |
|---|---|
| `NOT_REVIEWED` | Kontrol yeterli düzeyde değerlendirilmedi. |
| `FAIL` | Açık bulgu veya başarısız doğrulama bulunuyor. |
| `BLOCKED` | Gerekli erişim, yapılandırma veya test ortamı eksik. |
| `PASS` | Gerekçe, kanıt, inceleyen, tarih ve başarılı doğrulama testleri kaydedilmiş. |
| `NOT_APPLICABLE` | Kapsam dışı olduğu gerekçe, kanıt, inceleyen ve tarihle belgelenmiş. |

Açık kontroller kayıt kapısını engeller. `PASS` başarılı test gerektirir; `NOT_APPLICABLE` başarısız testi gizleyemez. Değişiklikten etkilenen kanıtı yeniden değerlendir. Kısıtlı kanıtlara referans ver; gerçek anahtarları ve özel verileri repoya ekleme.

## Kodlama ajanıyla kullanım

[Skill paketini](skills/master-project-guard/SKILL.md), referansları ve scriptleriyle birlikte ajanın desteklediği yöntemle kur. Reponun klonlanması skill'i otomatik etkinleştirmez.

Örnek istek:

> Master Project Guard ile bu projeyi SEC-01–SEC-27 kapsamında değerlendir. Yetkilendirilmiş düzeltmeleri uygula, ilgili olumsuz senaryoları ve normal kullanıcı akışlarını test et; kanıtları ve açık kontrolleri raporla.

Uygun `templates/` bölümünü mevcut proje talimatına birleştir ve yolları düzelt. Diğer örnekler [WORKFLOWS.md](prompts/WORKFLOWS.md) dosyasındadır.

## Repo içeriği

| Yol | Amaç |
|---|---|
| [SECURITY_STANDARD.md](SECURITY_STANDARD.md) | Ayrıntılı kontrol gereksinimleri ve birincil teknik kaynaklar. |
| [docs/SECURITY_STANDARD.tr.md](docs/SECURITY_STANDARD.tr.md) | Güvenlik standardının Türkçe sürümü. |
| [docs/INSTALLATION.md](docs/INSTALLATION.md) | Kurulum, skill entegrasyonu ve projeye uyarlama. |
| [docs/VERIFICATION.md](docs/VERIFICATION.md) | Doğrulama kanıtları ve bunların sınırları. |
| [prompts/WORKFLOWS.md](prompts/WORKFLOWS.md) | Tekrar kullanılabilir inceleme ve uygulama talimatları. |
| `scripts/` | Kayıt başlatma, doğrulama ve ortak kontrol modeli. |
| `templates/` | Proje talimatları, örnek kontrol kaydı ve isteğe bağlı CI akışları. |
| `skills/master-project-guard/` | Taşınabilir skill talimatları, referansları ve scriptleri. |
| `tests/` | Kayıt araçlarının davranış testleri. |
| `.github/workflows/tooling-tests.yml` | Bu reponun yardımcı araç test akışı. |

## Testler ve CI entegrasyonu

```bash
python3 -m unittest discover -s tests -v
```

13 birim testi; başlatmayı, mevcut kayıtları, geçersiz verileri, durum koşullarını ve yol korumalarını sınar. Etkin akış bunları `main` gönderimlerinde, pull request'lerde ve elle başlatıldığında çalıştırır. Bkz. [doğrulama kanıtları](docs/VERIFICATION.md).

Hedef proje akışları etkin olmayan `.yml.example` şablonlarıdır. Uyarlamada script yollarını, kayıt erişimini ve yayın bağımlılıklarını yapılandır. Şablonlar dal korumasını kurmaz veya uygulamayı yayımlamaz. Yayın kararı gerçek uygulama testleri ve inceleme kanıtlarını da gerektirir.

## Teknik kaynaklar

[Standart](docs/SECURITY_STANDARD.tr.md); OWASP, PHP, PostgreSQL, GitHub, Stripe ve Gitleaks'in birincil belgelerini kaynak gösterir. Hedef framework ve sağlayıcı sürümlerinin belgelerini doğrula. Bu temel, dış bir sertifikasyon programına uygunluk iddiası taşımaz.

Dokümantasyon sürümü: **1.1.0**.
