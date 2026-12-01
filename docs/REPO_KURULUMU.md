# Repo kullanımı ve taşıma

Bu kitin adı **ayaz10-project-guard**. Kaynak dosyaları, rehberi, testleri ve taşınabilir skill kaynakları aynı repoda tutulur.

## Git bundle dosyasından açma

Git bundle, commit geçmişini içeren taşınabilir bir Git deposudur. Git kurulu bir bilgisayarda bundle dosyasının bulunduğu klasörde:

~~~bash
git clone ayaz10-project-guard.bundle ayaz10-project-guard
cd ayaz10-project-guard
python3 -m unittest discover -s tests -v
~~~

Windows Python komutu kurulumuna göre py -3 veya python olabilir. Klonlanan deponun origin adresi başlangıçta yerel bundle dosyasıdır; GitHub deposuyla otomatik bağlantı kurulmuş sayılmaz.

## Yeni projede kullanma

Ana rehber AYAZ10_PROJE_GUVENLIGI.md dosyasındadır. İlgili şablonu mevcut proje talimatına birleştir; proje yolunu belirleyerek başlatıcıyı önce önizleme, sonra --apply ile çalıştır.

Güvenlik kayıtları hedef projede kalır. Kendi değerlendirme repo'suna müşteri verisini veya gerçek tarama raporlarını taşımak gerekmez.

## GitHub'a ilk aktarım

Uzak repo henüz oluşturulmadıysa, yetkili GitHub oturumuyla **private** görünürlükte ayaz10-project-guard adında boş bir depo oluşturulur. İkinci bir README, lisans veya .gitignore oluşturulmaz; bunlar mevcut içerikle çakışabilir.

GitHub'ın oluşturulan repo için gösterdiği gerçek adresi kullan. Adresi tahmin edip başka depoya gönderme. Mevcut origin bundle dosyasını gösteriyorsa onu ayrı adla koruyup GitHub remote'unu ekleyebilirsin:

~~~bash
git remote rename origin bundle-source
git remote add origin GITHUB_TARAFINDAN_GOSTERILEN_GERCEK_REPO_ADRESI
git push -u origin main
~~~

Bu metin aktarımın başarıyla yapıldığına dair kayıt değildir. Uzak URL, içerik ve CI sonucu ayrıca doğrulanır. Kullanıcı farklı görünürlük isterse buna göre işlem yapılır; varsayılan özel depodur.

## Skill kaynakları

skills/ayaz10-proje-guvenligi klasörü standardı uygulayan skill'in taşınabilir kaynaklarını içerir. README veya kullanıcı rehberini skill dosyası sanma; giriş dosyası SKILL.md'dir.

Repo kaynak kopyası ile kullanılan ajana kurulmuş sürüm ayrı olabilir. Bir değişiklikten sonra gerçek kurulum yöntemini kullanarak skill'i güncelle ve doğrula. Kaynak klasörünü görmek otomatik kurulduğunu göstermez.

## CI

Kitin kendi test workflow'u .github/workflows/tooling-tests.yml içindedir. Hedef uygulamanın kayıt kapısı templates/security-gate.yml.example dosyasından uyarlanır.

Hedef projede .security kayıtları CI tarafından okunabilecek yerde bulunmalıdır. Gizli kanıtların kendisini public repoya koyma; erişimi kontrollü kanıt referansı kullan. Kayıt kapısının geçmesi için gerçek testlerin sonucunu ayrıca değerlendirmek gerekir.
