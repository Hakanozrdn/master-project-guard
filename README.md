# Ayaz10 Project Guard

**Video kaynaklı 27 güvenlik kontrolünü projelerde uygulanabilir işe ve doğrulanabilir sonuca dönüştüren Türkçe çalışma kiti.**

Ana belge: [AYAZ10_PROJE_GUVENLIGI.md](AYAZ10_PROJE_GUVENLIGI.md)

## İçerik

| Dosya / dizin | Amaç |
|---|---|
| AYAZ10_PROJE_GUVENLIGI.md | 27 kontrol, uygulama adımları, kabul testleri, proje profilleri ve resmi kaynaklar |
| docs/VIDEO_GOZLEM_DENETIMI.md | Videodaki sıra, zamanlar ve ekrandaki örnekler |
| prompts/PROMPTLAR.md | Yeni proje, mevcut proje, yayın öncesi kontrol ve sır sızıntısı için talimatlar |
| scripts/init_project_security.py | Projede 27 maddelik inceleme kaydı oluşturma |
| scripts/validate_security_gate.py | Kayıt yapısı ve tamamlanma kontrolü |
| scripts/security_model.py | Ortak kontrol kimlikleri ve doğrulama kuralları |
| templates/ | Proje talimatı, kontrol kaydı ve CI örnekleri |
| tests/ | Yardımcı araçların davranış testleri |
| skills/ayaz10-proje-guvenligi/ | Aynı standardı kullanan taşınabilir skill kaynak kopyası |
| docs/DOGRULAMA.md | Bu kit hazırlanırken gerçekten yapılan kontroller ve sınırlar |

## Hızlı başlangıç

Python 3.10+ gerekir; üçüncü taraf Python bağımlılığı yoktur. Hedef proje klasörü mevcut olmalıdır. Repo klasöründe çalıştır:

~~~bash
python3 scripts/init_project_security.py --project-root "/mevcut/proje" --profile php-mysql --project-name "Proje Adı"
~~~

Önizleme doğruysa aynı komuta --apply ekle:

~~~bash
python3 scripts/init_project_security.py --project-root "/mevcut/proje" --profile php-mysql --project-name "Proje Adı" --apply
python3 scripts/validate_security_gate.py --project-root "/mevcut/proje"
~~~

Desteklenen profiller: php-mysql, web-api, mobile-api, static-site. Windows'ta kurulumuna göre python3 yerine py -3 veya python kullanabilirsin.

Başlangıçta 27 kontrolün tamamı NOT_REVIEWED olduğu için validator çıkış kodu 1 döndürür. Bu beklenen sonuçtur; gerçek inceleme tamamlanmadan kayıt geçmez.

## İşleyiş

1. Projenin mimarisini ve kapsamını belirle.
2. Gerçek kod ve çalışma ortamı üzerinden kontrolleri incele.
3. Bulguları düzelt; olumsuz ve normal kullanım testlerini çalıştır.
4. .security/controls.json içine gerçek kanıtları yaz; .security/REPORT.md raporunu tamamla.
5. Validator'ı çalıştır; yayın sürecine bağlanacaksa CI ve dağıtım bağımlılığını ayrıca kur.

Başlatıcı mevcut .security klasörünü, uygulama kodunu ve proje talimatlarını değiştirmez. Yeniden çalıştırma var olan kayıtları silmez veya sıfırlamaz.

## Gerçekte neyi doğrular?

Bu kit bir güvenlik tarayıcısı veya otomatik düzeltme motoru değildir. Validator; 27 kontrolün varlığını, durumlarını, gerekli kanıt/test alanlarını ve kayıt biçimini denetler. Kanıtın içeriğini, uygulamanın güvenliğini veya testlerin gerçekten çalıştırıldığını kendi başına doğrulamaz.

Gerçek güvenlik uygulaması, skill veya geliştiricinin proje kodunu incelemesi, uygun değişiklikleri yapması ve testleri çalıştırmasıyla oluşur. Hiçbir profil kontrolleri otomatik PASS veya NOT_APPLICABLE yapmaz.

## Ajanlarla kullanım

Ana rehberi proje bağlamına ekle. Mevcut AGENTS.md / CLAUDE.md talimatlarını koruyarak templates altındaki ilgili bölümü birleştir; rehberin yolunu düzelt.

Skill çağrısı için örnek:

> Ayaz10 Proje Güvenliği ile bu projede 27 kontrolü uygula; eksikleri düzelt, testleri çalıştır ve kanıtlarıyla raporla.

Repo içindeki skill kaynak klasörü tek başına her bilgisayarda otomatik kurulum anlamına gelmez. Kullanılan ajanın kişisel/proje skill mekanizmasına ayrıca eklenmelidir.

## Test

~~~bash
python3 -m unittest discover -s tests -v
~~~

Hedef proje CI örnekleri pasif .yml.example dosyalarıdır; checkout sürümü doğrulanmış tam SHA ile sabitlenmiştir. Kullanımdan önce dosya yollarını, runner uyumluluğunu ve yayın işinin bu kontrole bağlı olduğunu doğrula. Kitin kendi test workflow'u .github/workflows/tooling-tests.yml içindedir. Hazır workflow ile GitHub üzerinde doğrulanmış çalışma farklı durumlardır; gerçek sonuç için docs/DOGRULAMA.md dosyasına bak.

## Kaynak ve kapsam

CLAUDE-1.mp4 adlı kullanıcı videosunun görsel 27 maddesi temel alınmıştır. Ses transkripsiyonu üretilmemiştir. Video dosyası dağıtıma eklenmemiştir; orijinal videonun sonunda reklam edilen ayrı kit elde edilmemiştir.

Teknik genişletmeler OWASP, PHP, PostgreSQL, GitHub, Stripe ve Gitleaks'in resmi kaynaklarıyla karşılaştırılmıştır. Kaynak bağlantıları ana belgededir.

Sürüm 1.0.0 — 1 Aralık 2026. Ayaz10 için hazırlanmıştır; açık kaynak lisansı seçilmemiştir.
