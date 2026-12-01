# Master Project Guard — Güvenlik Standardı

**Sürüm:** 1.1.0

**Dokümantasyon incelemesi:** 1 Aralık 2026

**Kapsam:** Yeni ve mevcut web uygulamaları, API'ler, PHP/MySQL projeleri, mobil uygulama sunucuları, statik siteler ve yerel ağ kurulumları.

**Dil:** Türkçe · [English](../SECURITY_STANDARD.md)

Master Project Guard, geliştirme ekipleri ve kodlama ajanları için yapılandırılmış bir uygulama güvenliği inceleme süreci sunar. 27 kontrol alanını; uygulama gereksinimleri, kabul testleri ve kanıt ölçütleriyle birleştirerek geliştirme ve yayın incelemesinde tutarlı karar verilmesini sağlar.

Standart farklı teknolojilere uyarlanabilir. Gereksinimler her projenin gerçek mimarisine, kimlik modeline, dağıtım ortamına ve iş akışlarına göre uygulanır. Yardımcı komut satırı araçları inceleme kayıtlarını oluşturur, kayıt biçimini ve tamlığını denetler; uygulama incelemesi, düzeltme ve testler ayrıca yürütülen mühendislik çalışmalarıdır.

## İçindekiler

1. [Amaç ve kapsam](#1-amaç-ve-kapsam)
2. [Her projede çalışma düzeni](#2-her-projede-çalışma-düzeni)
3. [27 kontrolün kapsamı](#3-27-kontrolün-kapsamı)
4. [Uygulama ve doğrulama ölçütleri](#4-uygulama-ve-doğrulama-ölçütleri)
5. [Proje türüne göre uyarlama](#5-proje-türüne-göre-uyarlama)
6. [Kayıtlar ve yayın kararı](#6-kayıtlar-ve-yayın-kararı)
7. [Repo araçlarını kullanma](#7-repo-araçlarını-kullanma)
8. [Ajanlara verilecek ana talimat](#8-ajanlara-verilecek-ana-talimat)
9. [Tamamlayıcı inceleme alanları](#9-tamamlayıcı-inceleme-alanları)
10. [Kaynaklar](#kaynaklar)

## 1. Amaç ve kapsam

Bu standart kimlik doğrulama, yetkilendirme, veri izolasyonu, sırlar, veri aktarımı, girdi işleme, tarayıcı korumaları, dosya yükleme, ödeme, bağımlılıklar, üretim yapılandırması ve doğrulama kalitesini değerlendirmek için kullanılır. Her kontrol belirli bir proje sürümünün kodu, çalışan davranışı, testleri ve kanıtlarıyla ilişkilendirilir.

27 kontrol tekrar kullanılabilir bir temel oluşturur. Uygulamadaki tüm tehditleri tüketmez; mevzuata uygunluk, sertifika veya hiçbir güvenlik açığı bulunmadığı sonucunu doğurmaz. Ek güven sınırları ve riskler ortaya çıktığında inceleme kapsamı genişletilir. [Resmi teknik kaynaklar](#kaynaklar), kontrol gereksinimlerinin teknik dayanaklarını sunar.

**Kanıt ilkesi:** “Dosyada kural var”, “kod düzeltildi” ve “davranış test edildi” farklı sonuçlardır. Her kontrol, çalışılan proje ve sürüm için yeniden değerlendirilir. Skill'in kurulması veya reponun kopyalanması diğer uygulamalarda kendiliğinden değişiklik yapmaz.

## 2. Her projede çalışma düzeni

### A. Projeyi tanı

Önce mevcut proje talimatlarını, değişiklikleri, çalışma komutlarını ve mimariyi oku. Proje kökünü kesinleştir. Kullanıcının devam eden değişikliklerini koru.

Aşağıdaki soruları proje kaydına cevapla:

- Uygulama hangi dil, framework, veritabanı ve barındırma ortamını kullanıyor?
- İnternet, yerel ağ veya yalnızca cihaz içi kullanım mı söz konusu?
- Kullanıcı, yönetici, personel ve müşteri rolleri neler?
- Bir kayıt kime ve hangi kuruma/tenant'a ait?
- Kimlik doğrulama çerez, bearer token veya dış kimlik sağlayıcısı üzerinden mi?
- Ödeme, yükleme, dış API, webhook ve parola sıfırlama özellikleri var mı?
- Hangi test ortamına ve hangi test hesaplarına erişim var?
- Canlı yapılandırmada doğrulanamayan veya yetki gerektiren alanlar neler?

### B. 27 kontrolü kaydet

Her maddeyi SEC-01 ile SEC-27 arasında sabit kimlikle takip et. Başlangıç durumu NOT_REVIEWED olur. Özellik bulunmayan kontrolleri kendiliğinden geçmiş sayma; yokluğu incelendikten sonra gerekçeli NOT_APPLICABLE yaz.

### C. Düzelt ve yeniden test et

Gerçek bulguları etkisine göre sırala. Önce aktif sır sızıntısı, başka kullanıcıya ait veriye erişim, yetkisiz yönetim işlemi, SQL enjeksiyonu ve sahte ödeme kabulü gibi önemli sorunları ele al. Her düzeltmeyi mevcut mimariye uygun küçük değişikliklerle yap.

Başarısız olması gereken isteğin reddedilmesini ve geçerli kullanıcı akışının çalışmaya devam etmesini birlikte test et. İki ayrı kullanıcı/tenant ile yapılan erişim testi, tek yönetici hesabıyla yapılan testten farklıdır.

### D. Kanıtla teslim et

Her sonuçta ilgili dosyayı, değişikliği, test adını/komutunu, ortamı, sürümü, gözlenen sonucu ve kontrol tarihini kaydet. Erişilemeyen sunucu ayarlarını BLOCKED bırak. Sadece kontrol kaydını doldurarak güvenli olduğunu iddia etme.

Bu standardın varsayılan inceleme kuralı: **27 madde içinde incelenmemiş, başarısız veya engelli kontrol varsa yayın incelemesi tamamlanmış sayılmaz.** Otomatik uygulama için bu kuralın CI ve dağıtım bağımlılıklarına ayrıca bağlanması gerekir.

## 3. 27 kontrolün kapsamı

| Kimlik | İncelenen alan | Beklenen doğrulama |
|---|---|---|
| SEC-01 | Kimlik doğrulama | Geçersiz, süresi dolmuş ve eksik kimlik reddedilir; geçerli giriş ve çıkış çalışır. |
| SEC-02 | Gizli API anahtarları | Sunucu sırları istemci paketinde bulunmaz; yetkisiz vekil API kullanımı reddedilir. |
| SEC-03 | Veritabanı erişimi ve sahiplik | Ayrı kullanıcı ve tenant'lar birbirinin kayıtlarına erişemez veya onları değiştiremez. |
| SEC-04 | HTTPS ve TLS | Hassas işlemler doğrulanan TLS kullanır; güvensiz aktarım kabul edilmez. |
| SEC-05 | Parola saklama | Uygun parola hash'i ve doğrulaması benzersiz salt ile çalışır. |
| SEC-06 | Sunucuda girdi doğrulama | Geçersiz türler, sınır değerleri ve yasak alanlar sunucuda reddedilir. |
| SEC-07 | XSS | Güvenilmeyen içerik ilgili gösterim bağlamında kod olarak çalışmaz. |
| SEC-08 | Güvenlik olay kayıtları | Olay ve gerekli uyarılar hassas değer sızdırmadan gözlemlenebilir. |
| SEC-09 | Yönetim yetkileri | Her ayrıcalıklı işlem sunucuda doğru izni denetler. |
| SEC-10 | SQL parametreleri | Kullanıcı girdisi veri olarak kalır; dinamik sorgu yapısı izinli seçenekler kullanır. |
| SEC-11 | Ortam yapılandırması | Kamuya açık ayarlar ile sırlar build ve dağıtım boyunca ayrı tutulur. |
| SEC-12 | İstek ve kaynak sınırları | Limit, yeniden açılma ve normal trafik davranışı doğrulanır. |
| SEC-13 | CORS | İzinli tarayıcı origin'leri çalışır; izinsiz origin korumalı yanıtı okuyamaz. |
| SEC-14 | Güvenlik başlıkları | Gerçek yanıtlar desteklenen akışları bozmadan gerekli politikaları uygular. |
| SEC-15 | Oturum çerezleri | Çerez nitelikleri, yenileme, sona erme ve geçersizleştirme test edilir. |
| SEC-16 | CSRF | Sahte durum değiştiren istek reddedilir; gerçek istek çalışır. |
| SEC-17 | Parola sıfırlama | Süresi dolan, kullanılan, değiştirilmiş ve eşleşmeyen token reddedilir. |
| SEC-18 | Dosya yükleme | Tür, içerik, boyut, depolama ve erişim sınırları olumsuz testlerle doğrulanır. |
| SEC-19 | Ödeme ve webhook | Sunucu toplamı, ödeme eşleşmesi, imza, tazelik ve tekrar işleme test edilir. |
| SEC-20 | Üretim hataları | Debug ayrıntıları ve hassas iç bilgiler dış yanıtlara yansımaz. |
| SEC-21 | Açıklı bağımlılıklar | İlgili duyurular değerlendirilir; güncellemeler tarama ve regresyon testinden geçer. |
| SEC-22 | Kullanılmayan bağımlılıklar | Kaldırılan paketlerin gereksizliği, temiz kurulum ve çalışan akışlarla doğrulanır. |
| SEC-23 | Açığa çıkan dosyalar | Yayın paketi ve bilinen hassas yollar özel içeriği ifşa etmez. |
| SEC-24 | Git geçmişindeki sırlar | Çalışma ağacı ve erişilebilir geçmiş belirtilen kapsamda taranır. |
| SEC-25 | Sır iptali ve yenileme | İhlal edilmiş anahtar çalışmaz; yeni anahtar geçerli işlemleri sürdürür. |
| SEC-26 | Bütüncül güvenlik incelemesi | Güven sınırları ve kontroller arasındaki ilişkiler kapsamlı değerlendirilir. |
| SEC-27 | Test ve raporlama | Düzeltmelerin güncel olumsuz/normal akış kanıtı vardır; açık işler görünür kalır. |

## 4. Uygulama ve doğrulama ölçütleri

Her bölüm ilgili uygulamanın ve çalışma ortamının incelenmesini gerektirir. Sadece bir kontrol listesi, yapılandırma etiketi veya kaynak kodu yorumu bulunması, maddenin PASS olması için yeterli değildir.

### SEC-01 — Sağlam kimlik doğrulama

**Yapılacak:** Mevcut güvenilir kimlik sağlayıcısını/framework mekanizmasını kullan. Korumalı işlemlerde kimliği sunucuda doğrula. Parola, oturum, çıkış ve hesap kurtarma akışlarını birlikte incele. Yönetici hesaplarında proje riskine uygun çok faktörlü doğrulamayı değerlendir. Kullanıcı kaydından gelen rol alanını yetki kaynağı kabul etme.

**Doğrulama:** Oturumsuz, geçersiz veya süresi dolmuş kimlikle korumalı API çalışmamalı. Geçerli kullanıcı erişebilmeli. Çıkış sonrası eski oturum kullanılamamalı; başarısız giriş mesajı hesabın varlığını gereksiz biçimde açığa çıkarmamalı.

**Kanıt:** Giriş/çıkış testleri, korumalı uç nokta listesi ve kimlik doğrulama yapılandırmasının sır içermeyen özeti. Kaynak: S18.

### SEC-02 — Gizli API anahtarlarını koruma

**Yapılacak:** Gizli anahtarları sunucuda veya uygun sır yönetiminde tut. Tarayıcı paketi, mobil uygulama paketi, HTML, source map ve istemciye gönderilen yapılandırmayı incele. Bir anahtarın adına bakarak karar verme; sağlayıcının “publishable/public” veya “secret” sınıflandırmasını doğrula. Gerçek gizli anahtar kullanması gereken işlemi yetkilendirilmiş sunucu uç noktasına taşı.

**Doğrulama:** Üretim build çıktısında sunucu sırrı bulunmamalı. Dış hizmeti kullanan kendi API'miz yetkisiz kişilere sınırsız vekil hizmet vermemeli. Yayımlanabilir anahtarın izinleri ve kısıtları sağlayıcıya uygun olmalı.

**Kanıt:** Anahtar envanteri; yalnızca ad, tür, kullanım yeri ve maskeli kimlik. Gerçek değer yazılmaz. Kaynak: S08.

### SEC-03 — Veritabanı yetkisi ve veri sahipliği

**Yapılacak:** Uygulamanın DB hesabına gerekli en düşük yetkileri ver. Kayıt erişimini oturumdan elde edilen kullanıcı ve kurum/tenant ile sınırla. İstemcinin gönderdiği owner_id veya tenant_id değerine güvenme. Bu denetimi okuma, güncelleme, silme, listeleme, dışa aktarma ve dosya indirmede uygula.

**Doğrulama:** A kullanıcısı B'nin kaydını kimliğini değiştirerek görememeli veya değiştirememeli. PostgreSQL RLS varsa test normal uygulama rolüyle yapılmalı; tablo sahibi ve BYPASSRLS/superuser gibi ayrıcalıklı roller yanıltıcı sonuç verebilir.

**Kanıt:** En az iki test hesabıyla izin matrisi; DB rolü/politika özeti ve başarısız erişim sonuçları. Kaynaklar: S14, S19.

### SEC-04 — HTTPS zorunluluğu

**Yapılacak:** Yayın alan adında geçerli TLS kullan. Tarayıcı navigasyonunu HTTPS'e yönlendir; hassas API istemcileri bilgiyi ilk istekte HTTP ile göndermesin. Sertifika doğrulamasını kapatan geçici kodları kaldır. Proxy arkasında güvenilir proxy tanımını ve gerçek protokol tespitini kontrol et.

**Doğrulama:** HTTPS bağlantısı sertifika hatası olmadan çalışmalı; karışık içerik ve güvensiz websocket kalmamalı. HTTP uçları hassas işlemi işlememeli. Mobil istemci sertifika hatasını kabul etmemeli.

**Kanıt:** Alan adı/ortam bazında TLS ve yönlendirme sonucu. Yerel ağ kullanımı tek başına şifreleme ihtiyacını ortadan kaldırmaz. HSTS ayrıca SEC-14 kapsamında değerlendirilir. Kaynak: S20.

### SEC-05 — Parolaları uygun algoritmayla hash'leme

**Yapılacak:** Parola saklayan sistemde güvenilir parola hash API'si ve benzersiz salt kullan. Yeni uygulamalarda Argon2id'yi değerlendir. OWASP'ın asgari seçeneklerinden biri 19 MiB bellek, 2 iterasyon, 1 paralelliktir; hedef sunucuda yük ve gecikmeyle birlikte ölç. Düz metin, geri çözülebilir saklama veya tek başına hızlı SHA-256 kullanma.

**Doğrulama:** Aynı parola için iki kayıt farklı salt/hash üretmeli; doğru parola kabul, yanlış parola red olmalı. Hash parametresi değişiminde güvenli yeniden hash yolu bulunmalı.

**Kanıt:** Algoritma/parametre ve doğrulama testleri; gerçek kullanıcı parolası veya hash dökümü rapora eklenmez. Dış kimlik sağlayıcısı kullanılıyorsa yerel parola saklama kapsamı ayrıca açıklanır. Kaynak: S01.

### SEC-06 — Sunucuda girdi doğrulama

**Yapılacak:** Tüm girişlerde tür, uzunluk, aralık, zorunluluk ve iş kuralı doğrulaması uygula. JSON, form, query, route parametresi, webhook ve dosya meta verilerini dahil et. Güncellenebilecek alanları açıkça seç; rol, fiyat, bakiye veya sahipliği toplu atamayla değiştirmeye izin verme.

**Doğrulama:** Negatif ve sıfır adetleri, aşırı büyük değeri, yanlış türü, beklenmeyen alanları ve sınır değerlerini test et. Tarayıcı doğrulaması atlanınca aynı kurallar sunucuda da uygulanmalı.

**Kanıt:** İstek şeması, test örnekleri ve beklenen hata/başarı sonuçları. Doğrulama; SQL parametreleri ve XSS çıktı kodlamasının yerine geçmez. Kaynak: S21.

### SEC-07 — XSS korunması

**Yapılacak:** Veriyi gösterildiği HTML, attribute, URL veya JavaScript bağlamına uygun işle. Framework'ün otomatik kaçışını koru; güvenilmeyen veriyi doğrudan HTML olarak yerleştiren noktaları incele. Zengin metin gerekiyorsa bakımı yapılan uygun HTML temizleyici kullan; düz metinde güvenli metin API'lerini tercih et.

**Doğrulama:** Test ortamında kaydedilen ve yansıtılan kullanıcı içeriği kod olarak çalışmamalı. Metin, bağlantı ve zengin metin akışları ayrı test edilmeli. Temizleme sonrası başka kütüphane içeriği yeniden tehlikeli biçime çevirmemeli.

**Kanıt:** İlgili render noktaları ve tarayıcı testleri. CSP, input validation ve HttpOnly tek başına bu kontrolü karşılamaz. Kaynak: S05.

### SEC-08 — Güvenlik olaylarını kaydetme ve izleme

**Yapılacak:** Başarısız giriş, yetki reddi, yönetici işlemi, önemli veri değişikliği ve ödeme doğrulama hatalarını izlenebilir kayda bağla. Kim, hangi eylemi, ne zaman, hangi sonuçla yaptı sorularını cevapla. Log erişimini, saklama süresini ve uyarı sorumlularını tanımla.

**Doğrulama:** Örnek olay oluştur; kaydın ve gereken uyarının ulaştığını kontrol et. Loglarda parola, token, tam ödeme verisi veya gereksiz kişisel veri bulunmamalı. Kullanıcı girdisi log satırlarını yanıltıcı biçimde bölememeli.

**Kanıt:** Maskelenmiş olay örneği ve uyarı testi. “Log yazılıyor” ifadesi tek başına aktif izleme kanıtı değildir. Kaynak: S22.

### SEC-09 — Yönetim yollarında yetki kontrolü

**Yapılacak:** Yönetim sayfalarını, API'leri, arka plan görevlerini ve dışa aktarma işlemlerini sunucu tarafında yetkilendir. Menü veya buton gizlemekle yetinme. Varsayılanı izin vermeme olarak ele al; rol/izin değişimini mevcut oturumlarda da değerlendir.

**Doğrulama:** Oturumsuz, standart kullanıcı, yetkisi kaldırılmış kullanıcı ve yöneticiyle aynı işlem denenmeli. Standart kullanıcı doğrudan URL/API çağrısıyla yönetim işlemi yapamamalı; doğru yetkiyle işlem çalışmalı.

**Kanıt:** Rol–işlem matrisi, middleware/policy konumları ve regresyon testi. Kaynak: S19.

### SEC-10 — Parametreli SQL sorguları

**Yapılacak:** Kullanıcı verisini SQL metnine birleştirme; prepared statement veya ORM'in güvenli parametre bağlamasını kullan. Dinamik kolon, tablo ve sıralama yönü için sabit izinli seçenekler kullan. SQL'in yapısal parçaları sıradan değer parametresiyle güvenli hale gelmiş sayılmaz.

**Doğrulama:** Tırnaklı/özel karakterli normal veri doğru saklanmalı ve sorgu yapısını değiştirmemeli. Ham SQL kullanılan bütün giriş noktaları gözden geçirilmeli. Yetkisiz kayıt erişimi için ayrıca SEC-03 uygulanmalı.

**Kanıt:** Sorgu çağrılarının diff'i ve sorgu testleri. PDO'da prepare kullanılmış olması, sonradan başka SQL parçasına yapılan güvensiz birleştirmeyi düzeltmez. Kaynak: S13.

### SEC-11 — Ortam değişkenlerinde istemci/sunucu ayrımı

**Yapılacak:** Her değişkeni kamuya açık yapılandırma veya sunucu sırrı olarak sınıflandır. Gerçek .env dosyalarını kaynak depoya koyma; örnek dosyada yalnızca açıklama ve boş/temsili değer bulunsun. Framework'ün istemciye taşıdığı değişken adlarını ve build sürecini incele. Ortam değişkeni kullanmak tek başına gizlilik garantisi değildir.

**Doğrulama:** Son build, statik JSON, source map, hata çıktısı ve deployment paketinde DB parolası veya sunucu sırrı olmamalı. Eksik zorunlu sırla uygulama anlaşılır ve güvenli biçimde başlatılmamalı.

**Kanıt:** Değişken adları, sınıflandırma ve artifact incelemesi. Sır değerlerini terminal çıktısına dökme. Kaynak: S23.

### SEC-12 — İstek ve kaynak sınırları

**Yapılacak:** Giriş, parola sıfırlama, arama, dosya yükleme ve maliyetli dış API işlemleri için ayrı sınırlar tanımla. Hesap, IP, oturum ve kaynak maliyetini uygun şekilde birleştir. Dağıtık sistemde sayaçların tutarlı olmasını ve proxy başlıklarının körlemesine güvenilmemesini sağla.

**Doğrulama:** Test ortamında küçük kontrollü istek grubuyla limit ve geri açılma davranışını gözle. Sınır aşıldığında uygun hata/429 üretildiğini; normal kullanımın çalıştığını göster.

**Kanıt:** Uç nokta bazında limit, pencere, gerekçe ve test sonucu. Değerleri kötüye kullanım riski, hizmet kapasitesi ve normal trafik ihtiyacına göre belirle; sabit bir saniyelik istek sayısı evrensel politika değildir. Kaynak: S24.

### SEC-13 — CORS politikasını sınırlandırma

**Yapılacak:** Gerekiyorsa izinli origin listesini şema, host ve port düzeyinde tanımla. Gelen Origin'i kontrolsüz biçimde yanıta kopyalama. Credential kullanan istekleri ve preflight davranışını ayrıca değerlendir. Aynı origin uygulamasında gereksiz CORS izni açma.

**Doğrulama:** İzinli ve izinsiz origin için tarayıcı testleri yap; dinamik yanıtlarda cache/Vary davranışını kontrol et. Origin taklit eden doğrudan istemci, geçerli kimlik ve yetki olmadan korumalı veriye ulaşamamalı.

**Kanıt:** İzin listesi, preflight ve gerçek istek sonuçları. CORS tarayıcının yanıt okuma kuralıdır; API'ye kimlerin istek gönderebileceğini tek başına belirlemez ve kimlik doğrulama yerine geçmez. Kaynak: S02.

### SEC-14 — Güvenlik başlıkları

**Yapılacak:** CSP, frame-ancestors/uygun X-Frame-Options, nosniff, Referrer-Policy ve gereken diğer başlıkları uygulamanın akışına göre belirle. CSP'yi gerçek script, font ve ödeme entegrasyonlarıyla doğrula. HSTS için geçerli HTTPS, alt alanlar ve sertifika sürekliliğini incele; includeSubDomains veya preload'u otomatik ekleme.

**Doğrulama:** Giriş, ana sayfa, hassas yanıt ve hata yanıtlarında gerçek başlıkları incele. İzinli gömme/ödeme akışı bozulmamalı; yasak gömme engellenmeli. Report-Only politikası uygulanmışsa bunun engelleme yapmadığını kaydet.

**Kanıt:** Ortam bazında yanıt başlıkları, CSP gözlemi ve uyumluluk testleri. Kaynak: S06.

### SEC-15 — Oturum çerezleri

**Yapılacak:** Oturum çerezlerinde Secure, HttpOnly ve akışa uygun açık SameSite seçimi kullan. Domain/Path kapsamını dar tut. Giriş ve yetki değişiminde oturum kimliğini yenile; çıkış, süre aşımı ve sunucu tarafı geçersizleştirmeyi tasarla.

**Doğrulama:** HTTPS yanıtındaki gerçek Set-Cookie değerlerini denetle; sadece yapılandırma dosyasını okumakla yetinme. Dış giriş/ödeme dönüşlerinin, çıkışın ve süresi dolan oturumun davranışını test et.

**Kanıt:** Hassas değerleri maskelenmiş çerez nitelikleri ve oturum yaşam döngüsü testleri. HttpOnly script'in çerezi okumasını engeller, sayfadaki XSS'i ortadan kaldırmaz. SameSite=Lax bazı çapraz site üst seviye güvenli navigasyonlarda çerez gönderebilir. Kaynak: S03.

### SEC-16 — CSRF korunması

**Yapılacak:** Tarayıcının otomatik kimlik bilgisi gönderdiği durum değiştiren işlemlerde framework'ün uygun CSRF savunmasını kullan. Token, origin doğrulaması ve desteklenen ek katmanları mimariye göre belirle. GET ile veri değiştirme. Webhook'ları kullanıcı oturumundan ayrı imza doğrulamasıyla ele al.

**Doğrulama:** Eksik, yanlış veya başka oturumdan alınmış token ile işlem reddedilmeli. İzinli gerçek form akışı çalışmalı. Dış origin'den gönderilen test isteği sonuç üretmemeli.

**Kanıt:** Kimlik taşıma modeli, korunan işlem listesi ve testler. SameSite çoğu kurulumda ek savunmadır. Yalnız bearer header kullanan, otomatik kimlik taşımayan istemcide farklı değerlendirme gerekiyorsa bunu kanıtla; bütün API'leri otomatik kapsam dışı bırakma. Kaynak: S04.

### SEC-17 — Parola sıfırlama

**Yapılacak:** Tahmin edilemez, yeterli rastgeleliğe sahip, süreli ve tek kullanımlık token üret. Güvenli sakla; sıfırlama adresini güvenilir yapılandırmadan üret. Hesap var/yok cevaplarını ve istek sıklığını gözden geçir. Parola değişimi sonrası eski oturumların davranışını tanımla.

**Doğrulama:** Süresi dolan, tekrar kullanılan, değiştirilmiş veya başka kullanıcıya ait token reddedilmeli. Token'ın başarıyla kullanılmasından sonra ikinci kullanım engellenmeli; günlüklerde token kalmamalı.

**Kanıt:** Yaşam süresi gerekçesi ve olumsuz testler. Süreyi ürünün riski ve hesap kurtarma gereksinimlerine göre seç. Kaynak: S17.

### SEC-18 — Dosya yükleme

**Yapılacak:** İzinli uzantı/tür, içerik işareti, byte boyutu ve gerekiyorsa çözülmüş görüntü/arşiv sınırlarını kontrol et. İstemcinin Content-Type bildirimine tek başına güvenme. Dosya adını güvenli üret; dosyayı çalıştırılamayan depoda tut. Yükleme ve indirme yetkilerini birlikte uygula. Gereken formatlarda zararlı içerik taramasını değerlendir.

**Doğrulama:** Sahte uzantı/MIME, aşırı büyük dosya, yol taşıyan ad ve başka kullanıcıya ait indirme isteği reddedilmeli. Geçerli dosya doğru kullanıcıya açılmalı.

**Kanıt:** Dosya politikası, depolama/indirme yolu ve testler. Sınırları desteklenen biçimlere, kaynak bütçesine ve iş ihtiyacına göre belirle; tür ve boyut kontrolü içerik incelemesinin yerini tutmaz. Kaynak: S07.

### SEC-19 — Fiyat, ödeme ve webhook

**Yapılacak:** Ürün fiyatı, indirim, vergi, para birimi ve toplamı sunucudaki güvenilir veriden hesapla. İstemciden gelen “ödendi” alanını veya başarı sayfasını ödeme kanıtı kabul etme. Sağlayıcı sonucunu sipariş, tutar, para birimi ve alıcı hesapla eşleştir.

Webhook'ta sağlayıcının resmi imza yöntemini uygula. Örneğin Stripe imzayı değiştirilmemiş raw body üzerinden doğrular. Zaman tazeliği, tekrarlı olay ve sıra dışı teslimat için ayrı davranış tasarla; aynı olayı ikinci kez işlemek ikinci teslimat yaratmamalı.

**Doğrulama:** Değiştirilmiş fiyat; yanlış tutar/para birimi; imzasız/değiştirilmiş/eski webhook; iki kez gelen geçerli olay ve geç gelen olay test edilir.

**Kanıt:** Test ödeme sağlayıcısı olayları ve sipariş durum geçişleri. Gerçek kart verisi kullanılmaz. Kaynaklar: S09, S10.

### SEC-20 — Üretimde debug ve hata ayrıntıları

**Yapılacak:** Üretim ortamında debug ekranlarını, ayrıntılı stack trace'i ve geliştirme uçlarını kapat. Kullanıcıya anlamlı genel hata ve takip kodu sun; teknik ayrıntıyı erişimi sınırlı iç loga yaz. Üretim paketinin gerçekten doğru ayarla çalıştığını kontrol et.

**Doğrulama:** Kontrollü hata DB bağlantısı, dosya yolu, SQL, token veya framework iç ayrıntısını kullanıcıya göstermemeli. İç ekip aynı hata referansını logda bulabilmeli.

**Kanıt:** Üretime eşdeğer ortamda hata yanıtı ve maskelenmiş iç kayıt. Sadece ekranı gizlemek sunucu loglarının da güvenli olduğunu göstermez. Kaynak: S25.

### SEC-21 — Açıklı bağımlılıkları güncelleme

**Yapılacak:** Kullanılan ve kilit dosyasında çözümlenen bağımlılıkları güncel resmi advisory verisiyle karşılaştır. Doğrudan ve geçişli paketleri dahil et. Etkilenen sürümü, düzeltilen sürümü ve uygulamadaki kullanımını belirle. Uyumlu güvenlik yamasını uygula; körlemesine tüm paketleri en yeni ana sürüme taşıma.

**Doğrulama:** Lockfile güncellenmeli, yeniden tarama ve ilgili regresyon/build testleri çalışmalı. Tarama yapılamadıysa “açık yok” yazılmaz.

**Kanıt:** Araç sürümü, tarih, tarama kapsamı ve kalan bulgular. İncelemede gerçek paket kimliklerini ve bunlara ait güvenlik duyurularını kullan. Kaynak: S26.

### SEC-22 — Kullanılmayan bağımlılıkları kaldırma

**Yapılacak:** Kullanılmadığı görünen paketleri import, dinamik yükleme, build ayarı, eklenti ve çalışma zamanı açısından incele. Gereksiz paketleri manifest ve lockfile'dan kontrollü kaldır. Bir arama sonucunda import çıkmaması tek başına yeterli değildir.

**Doğrulama:** Temiz kurulum, build, ilgili ekran/özellik ve testler çalışmalı. Geliştirme paketi kaldırılırken CI veya derleme zinciri bozulmamalı.

**Kanıt:** Kaldırma gerekçesi, diff ve yeniden çalışma sonuçları. Kaynak: S26.

### SEC-23 — Açığa çıkan dosyalar

**Yapılacak:** Yayın kökünü ve artifact paketini incele. Gerçek .env, .git, DB yedeği, log, geçici arşiv, geliştirme yapılandırması ve özel kaynak dosyalarını herkese açık dizinden çıkar. İhtiyaç duyulan dosyayı web sunucusu kuralları ve yetkili indirme yoluyla koru.

**Doğrulama:** Kapsamdaki test ortamında bilinen hassas yollar içeriği döndürmemeli. SPA'nın bütün yollara 200 index.html vermesini sır sızıntısı veya güvenlik başarısı olarak otomatik yorumlama; yanıt gövdesini ve gerçek artifact'i değerlendir.

**Kanıt:** Paket listesi, document root ve yetkili kapsamda yanıt testi. Kaynak: S23.

### SEC-24 — Git geçmişinde sır taraması

**Yapılacak:** Mevcut çalışma ağacı ile erişilebilir Git geçmişini ayrı tara. Shallow clone veya eksik branch geçmişi varsa kapsam sınırını yaz. Sır tarama araçlarında maskeleme kullan; raporu herkese açık depoya ekleme.

**Doğrulama:** Kullanılan araç/sürüm, taranan referanslar ve sonuç kaydedilmeli. Son commit'te anahtar bulunmaması geçmişte bulunmadığı anlamına gelmez. GitHub'ın secret scanning kullanılabilirliğini repo/hesap özelliklerinden doğrula; bütün özel repolarda otomatik etkin varsayma.

**Kanıt:** Redakte rapor referansı, tarama komutu ve kapsam. Gerçek sızıntı bulunursa SEC-25 başlatılır. Kaynaklar: S11, S15.

### SEC-25 — Sızan sırları iptal etme ve değiştirme

**Yapılacak:** Açığa çıkan sırrı ihlal edilmiş kabul et. Sağlayıcı tarafında iptal/değiştirme, bağımlı servis güncelleme, test ve olay incelemesini planla. İptal sırasını gerçek istismar ve hizmet devamlılığına göre seç. Git geçmişini temizlemek sırrın iptali yerine geçmez.

**Doğrulama:** Eski anahtarın artık çalışmadığını, yeni anahtarla gereken işlemin çalıştığını ve yeniden sızıntı olmadığını doğrula. Canlı erişimi kesebilecek değişiklikleri mevcut yetki ve operasyon planına göre yürüt.

**Kanıt:** Sır değeri içermeyen iptal/değişim kaydı ve sağlayıcı sonucu. Sızıntı yoksa tarama kapsamı ve gerekçesiyle NOT_APPLICABLE değerlendirilebilir. History rewrite ayrı, koordinasyon gerektiren işlemdir. Kaynak: S12.

### SEC-26 — Bütüncül güvenlik incelemesi

**Yapılacak:** Kimlik, izinler, veri, ağ, dosyalar, iş kuralları, paketler ve ödemeler arasındaki bağlantıları incele. Bir kontrolün diğerindeki açığı gizlemediğini doğrula. Kritik akışlar için güven sınırlarını ve olası kötüye kullanım senaryolarını çıkar.

**Doğrulama:** İnceleme gerçek kod ve ortam bulgularına dayanmalı. Otomatik tarama bulgularına insan/ajan değerlendirmesi ekle. Gerektiğinde OWASP ASVS ile projeye uygun kapsamı genişlet.

**Kanıt:** Kapsam listesi, incelenen sürüm, bulgular ve erişim sınırları. Bu 27 kontrolün tamamlanması ASVS sertifikası veya tüm açıkların yokluğu anlamına gelmez. Kaynak: S16.

### SEC-27 — Test, yeniden test ve raporlama

**Yapılacak:** Her önemli düzeltmeden sonra ilgili olumsuz test ve normal kullanım testi çalıştır. Değişen kodla önceki bulgunun yeniden üretilemediğini göster. Raporu kontrol kimliği, etki, konum, düzeltme, test ve kalan işlerle tamamla.

**Doğrulama:** Çalıştırılmayan test, ilgili test alanında NOT_RUN; erişim engeli BLOCKED; gerçek başarısızlık FAIL olarak kaydedilmeli. Eski sürüm kanıtını yeni değişiklik için otomatik geçerli sayma.

**Kanıt:** Son sürüm/commit, test tarihi ve sonuç. Çözülmemiş bulgular son inceleme kararında görünür kalmalıdır. Kaynak: S16.

## 5. Proje türüne göre uyarlama

| Profil | Özellikle kontrol edilecek alanlar | Yanlış genellemeden kaçın |
|---|---|---|
| PHP/MySQL | PDO sorguları, session/cookie, CSRF, dosya depolama, document root, üretim hata ayarı, DB yetkisi | MySQL kurulumunda PostgreSQL RLS komutları kullanma. Kullanıcı/tenant kısıtını uygulama sorguları ve izin sistemiyle doğrula. |
| Web/API | Sunucu işlemleri, kimlik middleware'i, istemci build'i, CORS, yetki, webhook ve maliyetli API | Framework kullanımı tek başına bütün uçların korunduğunu göstermez. |
| Mobil + API | Sunucu yetkisi, uygulama paketindeki sırlar, token saklama/yenileme, TLS, varsa WebView | CORS native istemciyi korumaz. Sunucu sırrını mobil pakete koymak gizlemek değildir. |
| Statik site | Yayın dosyaları, üçüncü taraf scriptler, HTTPS, başlıklar, build sırları, varsa form servisi | Yerel backend yok diye harici form/ödeme/analytics entegrasyonlarını yok sayma. |
| Yerel ağ sistemi | Rol/veri izolasyonu, TLS dağıtımı, dosya paylaşımı, log ve yönetim uçları | “LAN içinde” ifadesi kimlik veya yetki kontrolünün yerine geçmez. İlgili ana profili seç, LAN ayrıntılarını kapsam kaydına ekle. |

Kapsam dışı kararı, projenin incelenmiş özelliklerine göre verilir. Var olan projeyi sırf bu standardı uygulamak için başka framework'e taşımak gerekmez.

## 6. Kayıtlar ve yayın kararı

| Durum | Anlamı | Varsayılan yayın kararı |
|---|---|---|
| NOT_REVIEWED | Henüz yeterli inceleme/test yapılmadı | Engeller |
| FAIL | Eksiklik veya başarısız test var | Engeller |
| BLOCKED | Ortam, erişim veya başka bağımlılık nedeniyle doğrulanamıyor | Engeller |
| PASS | Uygulama ve gerekli testler için güncel kanıt var | Diğer kontroller de değerlendirilir |
| NOT_APPLICABLE | Özellik/kapsam nedeniyle uygulanmıyor; gerekçe ve kanıt var | İnceleme kaydıyla kabul edilir |

Tamamlanmış PASS veya NOT_APPLICABLE kaydı; gerekçe, somut kanıt referansı, saat dilimli kontrol tarihi ve inceleyen bilgisi taşır. PASS için ayrıca başarılı test gerekir. Başarısız testi kapsam dışı etiketiyle gizleme.

Kanıt kaydında test ortamını ve commit/build kimliğini belirt. Bir dosya yolu yazılması, aracın dosyanın içeriğini doğruladığı anlamına gelmez. Yardımcı validator kayıt yapısını denetler; testleri çalıştırmaz, uygulamayı taramaz, dış kanıtın gerçekliğini ispatlamaz.

**Yayın sürecine bağlama:** Kontrol komutunu CI'a eklemek tek başına yayın engeli kurmaz. Yayın işi bu kontrolün başarısına bağımlı olmalı; gerekiyorsa ilgili branch/ruleset kontrolü zorunlu kılınmalıdır. Mevcut repo ve dağıtım düzeni görülmeden “yayın kilidi kuruldu” denmez.

Her raporda şu sonuçlardan biri açıkça yazılır: **hazır değil**, **kayıtlar tamam fakat teknik/yayın doğrulaması bekliyor**, veya kanıtlarıyla **tanımlı kapsam için yayın incelemesi tamamlandı**. Hiçbiri risksizlik garantisi değildir.

## 7. Repo araçlarını kullanma

Gerekli çalışma ortamı: Python 3.10 veya üzeri. Üç yardımcı Python dosyası birlikte bulunmalıdır; ek Python paketi gerekmez. Komutları repo kökünden çalıştır. [Kurulum ve entegrasyon](INSTALLATION.md) iş akışını, [doğrulama kaydı](VERIFICATION.md) ise bu kit üzerinde yapılan kontrolleri açıklar.

### 7.1 Yeni proje güvenlik kaydı

Aşağıdaki komutlarda repo klasörü içindesin. Proje yolunu kendi mevcut klasörünle değiştir. İlk komut yalnızca önizleme yapar:

~~~bash
python3 scripts/init_project_security.py --project-root "/mevcut/proje" --profile php-mysql --project-name "Proje Adı"
~~~

Kayıtları oluştur:

~~~bash
python3 scripts/init_project_security.py --project-root "/mevcut/proje" --profile php-mysql --project-name "Proje Adı" --apply
~~~

Windows'ta Python kurulumuna göre python3 yerine py -3 veya python kullan. Profil seçenekleri php-mysql, web-api, mobile-api ve static-site'tır.

Başlatıcı hedef projede .security/project.json, .security/controls.json ve .security/REPORT.md oluşturur. Uygulama kodunu ve mevcut AGENTS.md/CLAUDE.md dosyalarını değiştirmez. Mevcut .security üzerine yazmaz. Bütün maddeler NOT_REVIEWED başlar; profil seçimi güvenlik testi yapmaz.

### 7.2 Kayıt doğrulama

~~~bash
python3 scripts/validate_security_gate.py --project-root "/mevcut/proje"
python3 scripts/validate_security_gate.py --project-root "/mevcut/proje" --json
~~~

Çıkış kodları: 0 = kayıtlar gerekli koşulları karşılıyor; 1 = açık/engelli/başarısız kontrol var; 2 = geçersiz veya eksik kayıt. Rapor şablonu kendiliğinden güncellenmez; gerçek sonuçlarla doldurulur.

### 7.3 Sır taraması için isteğe bağlı araç

Gitleaks kuruluysa önce sürümünü ve yardımını doğrula. Aşağıdaki örnekler resmi CLI belgesindeki git/dir komut ailesini kullanır. Rapor klasörü repo dışında, erişimi sınırlandırılmış bir konum olmalıdır:

~~~bash
gitleaks version
gitleaks git --help
gitleaks dir --help
gitleaks git --redact --log-opts="--all" --report-format=json --report-path="/ozel-raporlar/git-secrets-redacted.json" "/mevcut/proje"
gitleaks dir --redact --report-format=json --report-path="/ozel-raporlar/worktree-secrets-redacted.json" "/mevcut/proje"
~~~

Önce rapor klasörünü kendi ortamında oluştur. Maskeleme olsa bile bulgu raporlarını public repoya koyma. --all yalnızca yerelde mevcut Git referanslarını kapsar; indirilmemiş veya silinmiş geçmişi sihirli biçimde getirmez. Bu komutlar entegrasyon örnekleridir; belirli bir projede tarama çalıştırıldığına dair kanıt sayılmaz. Kaynak: S15.

### 7.4 Projeye talimat ekleme

Mevcut proje talimatlarını koruyarak [AGENTS talimat örneğini](../templates/AGENTS-security-snippet.md) uygun bölüme birleştir. Rehberin proje içindeki yolunu gerçek konumuna göre düzelt. CLAUDE.md kullanan projeler için [eşdeğer talimat örneği](../templates/CLAUDE-security-snippet.md) kullanılabilir.

Hedef proje CI örnekleri .yml.example uzantısıyla pasiftir. actions/checkout v7.0.1 için tam commit SHA'sı [resmi kaynaktan](https://github.com/actions/checkout/commit/3d3c42e5aac5ba805825da76410c181273ba90b1) doğrulanarak sabitlenmiştir. Hedef projeye kopyalarken yolları, runner uyumluluğunu ve yayın işinin bağımlılığını kontrol et. Kitin yardımcı araç testleri .github/workflows/tooling-tests.yml dosyasında tanımlıdır; sonuç için gerçek workflow çalışmasını incele. Zorunlu branch koruması ayrıca kurulmalıdır.

## 8. Ajanlara verilecek ana talimat

Aşağıdaki metni erişim verdiğin gerçek projede kullan. Rehber ve araç dosyalarının konumunu belirt:

> Master Project Guard güvenlik standardını bu projeye uygula. Önce proje talimatlarını, mevcut değişiklikleri, mimariyi ve test ortamını incele. SEC-01–SEC-27 kontrollerinin her birini gerçek kod ve çalışma davranışı üzerinden değerlendir. Uygulanmayan özellikleri gerekçe ve kanıtla belirt. Bulguları etkisine göre sırala, kapsam içindeki düzeltmeleri yap, olumsuz senaryoları ve normal kullanım akışlarını test et. Her kontrolün durumunu gerekçe, dosya/sürüm, test, tarih ve kanıtla kaydet. Çalıştırılmayan veya erişilemeyen testi geçmiş sayma. Gerçek sırları çıktıya yazma. Mevcut uygulama yapısını koru; erişim veya canlı işlem yetkisi gerektiren somut bir engel varsa tamamlayabildiğin işleri bitirip engeli açıkça belirt. Sonuçta değişiklikleri, testleri, açık maddeleri ve yayın incelemesi durumunu raporla.

Ayrı iş akışları için [WORKFLOWS.md](../prompts/WORKFLOWS.md) kullanılabilir. Taşınabilir skill'in giriş dosyası [skills/master-project-guard/SKILL.md](../skills/master-project-guard/SKILL.md) konumundadır.

## 9. Tamamlayıcı inceleme alanları

Aşağıdaki alanlar projenin gereksinimlerine göre değerlendirilir. Temel kapsamı genişletirler; ayrı kapsam ve kanıt gerektirirler. Dahil edilen komut satırı araçları bu alanları otomatik denetlemez:

- Yedekten geri dönme testi, geri alma planı ve veri kurtarma sorumluluğu.
- Sunucunun kullanıcı adına dış URL çağırdığı sistemlerde SSRF ve ağ çıkış kısıtları.
- AI/MCP kullanan projelerde araç izinleri, güvenilmeyen içerik ve prompt injection sınırları.
- Çok kiracılı yapılarda toplu işlem, arama, cache, export ve arka plan görevlerinin izolasyonu.
- Mobil uygulamalarda cihaz depolaması, platform izinleri ve mağaza öncesi kontroller.
- Gizlilik, veri saklama, aydınlatma ve sözleşme yükümlülüklerinin ayrıca uzman incelemesi.

Bu teknik standart hukuki uygunluk kararı veya uygulama mağazası onayı sağlamaz.

## Kaynaklar

Kaynak kontrol tarihi: 1 Aralık 2026. İlkeler özetlenmiş ve proje testlerine uyarlanmıştır; kaynak metinleri yeniden yayımlanmamıştır. Uygulama sırasında kullanılan framework ve sağlayıcının kurulu sürümüne ait resmi belge ayrıca kontrol edilir.

| Kod | Birincil kaynak | İlgili alan |
|---|---|---|
| S01 | [OWASP Password Storage](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) | Parola hash'i |
| S02 | [OWASP CORS Security](https://cheatsheetseries.owasp.org/cheatsheets/CORS_Security_Cheat_Sheet.html) | Origin ve CORS sınırları |
| S03 | [OWASP Session Management](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html) | Çerez ve oturum |
| S04 | [OWASP CSRF Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html) | CSRF |
| S05 | [OWASP XSS Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html) | Çıktı güvenliği |
| S06 | [OWASP HTTP Headers](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html) | CSP, HSTS ve başlıklar |
| S07 | [OWASP File Upload](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html) | Dosya güvenliği |
| S08 | [Stripe API Keys](https://docs.stripe.com/keys) | Açık/gizli anahtar ayrımı |
| S09 | [Stripe Webhooks](https://docs.stripe.com/webhooks) | İmza, tekrar, raw body |
| S10 | [OWASP Payment Gateway Integration](https://cheatsheetseries.owasp.org/cheatsheets/Third_Party_Payment_Gateway_Integration_Cheat_Sheet.html) | Ödeme iş kuralları |
| S11 | [GitHub Secret Scanning](https://docs.github.com/en/code-security/concepts/secret-security/secret-scanning) | Geçmiş tarama |
| S12 | [GitHub Removing Sensitive Data](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) | Revoke/rotate ve geçmiş |
| S13 | [PHP PDO Prepared Statements](https://www.php.net/manual/en/pdo.prepared-statements.php) | SQL parametreleri |
| S14 | [PostgreSQL Row Security](https://www.postgresql.org/docs/current/ddl-rowsecurity.html) | RLS ve ayrıcalıklı roller |
| S15 | [Gitleaks resmi deposu](https://github.com/gitleaks/gitleaks) | Sır tarama komutları |
| S16 | [OWASP ASVS](https://asvs.owasp.org/) | Genişletilebilir doğrulama çerçevesi |
| S17 | [OWASP Forgot Password](https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html) | Sıfırlama token'ı |
| S18 | [OWASP Authentication](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html) | Kimlik doğrulama |
| S19 | [OWASP Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) | Nesne ve işlem yetkisi |
| S20 | [OWASP Transport Layer Security](https://cheatsheetseries.owasp.org/cheatsheets/Transport_Layer_Security_Cheat_Sheet.html) | HTTPS/TLS |
| S21 | [OWASP Input Validation](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html) | Girdi doğrulama |
| S22 | [OWASP Logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) | Olay kayıtları |
| S23 | [OWASP Secrets Management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) | Sır yaşam döngüsü |
| S24 | [OWASP REST Security](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html) | API sınırları |
| S25 | [OWASP Error Handling](https://cheatsheetseries.owasp.org/cheatsheets/Error_Handling_Cheat_Sheet.html) | Üretim hataları |
| S26 | [OWASP Vulnerable Dependency Management](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.html) | Bağımlılık açıkları |
