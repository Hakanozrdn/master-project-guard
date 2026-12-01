# Ayaz10 Proje Güvenliği — Kullanım Talimatları

Bu metinler videodan kopyalanmış tam prompt'lar değildir. Videonun görünür 27 ilkesini uygulamak için hazırlanmıştır. Proje yolunu, rehberin yolunu ve erişilebilir test ortamını görev bağlamında belirt.

## 1. Yeni proje

> Ayaz10 Proje Güvenliği Standardını projenin başlangıç gereksinimlerine ekle. Önce uygulamanın kullanıcılarını, rollerini, verilerini, dış servislerini, ödeme ve yükleme özelliklerini belirle. Mevcut proje talimatlarına uy. SEC-01–SEC-27 için başlangıç kaydı oluştur; bütün maddeler NOT_REVIEWED başlasın. Mimariye uygun güvenlik önlemlerini geliştirme işlerine dahil et. Özellik geliştikçe ilgili olumsuz senaryoları ve normal kullanıcı akışlarını test et. Kanıtı olmayan maddeyi PASS sayma. Sonuçta uygulanan işleri, testleri ve açık kontrol listesini göster.

## 2. Mevcut projeyi incele ve düzelt

> Bu projeye Ayaz10 Proje Güvenliği Standardını uygula. Önce çalışma ağacını, proje talimatlarını, mimariyi ve testleri incele. 27 kontrolün her birinde gerçek dosya/işlem üzerinden mevcut durumu tespit et. Bulguları etkisine göre sırala, kapsam içindeki düzeltmeleri mevcut yapıyı koruyarak yap ve ilgili testleri çalıştır. Var olan güvenlik kayıtlarını silme veya sıfırlama. Ortam erişimi bulunmayan kontrolleri BLOCKED, bulunmayan özellikleri gerekçeli NOT_APPLICABLE olarak kaydet. Açık sorunu veya çalıştırılmamış testi başarı diye sunma.

## 3. Yayın öncesi kontrol

> Bu sürüm için Ayaz10'un 27 maddelik yayın incelemesini tamamla. Kod sürümünü, test ortamını ve üretimle farklarını kaydet. Kimlik/rol/tenant, fiyat ve ödeme, sır sızıntısı, upload, bağımlılıklar ve üretim yapılandırmasını kontrol et. İlgili testleri gerçek sonuçlarıyla raporla. Kayıt validator'ını çalıştır; bunun yalnızca kayıt biçimi/tamlığı kontrolü olduğunu belirt. CI, dağıtım bağımlılığı ve branch/ruleset zorunluluğu varsa ayrı doğrula. Eksik erişim, başarısız test veya açık bulgu varken “yayına hazır” sonucu verme. Görevde ayrıca yetkilendirilmediyse dağıtımı başlatma.

## 4. Kimlik ve veri izolasyonu

> SEC-01, SEC-03, SEC-09, SEC-15 ve SEC-16'yı birlikte incele. Anonim, normal kullanıcı, başka tenant kullanıcısı ve yönetici rollerinde korumalı işlemleri test et. Okuma, yazma, listeleme, dışa aktarma, dosya indirme ve arka plan işlerini dahil et. İstemciden gönderilen sahiplik veya rol alanının sunucu yetkisini değiştirmediğini göster. Çerez, CSRF ve oturum yaşam döngüsünü kullanılan kimlik modeline göre değerlendir. Bulgu varsa düzelt ve ilgili testleri tekrarla.

## 5. Ödeme kontrolü

> SEC-19'u bu sağlayıcının resmi belgelerine göre uygula. Fiyat, indirim, tutar, para birimi ve sipariş bağlantısını sunucuda doğrula. Başarı sayfasını ödeme kanıtı kabul etme. Webhook imzası, zaman tazeliği, tekrar teslim, olay sırası ve idempotent işleme davranışını test ortamında doğrula. Gerçek ücret tahsil etme; mevcut yetki kapsamını koru. Açık veya erişilemeyen kontrolü açıkça raporla.

## 6. Sır sızıntısı incelemesi

> SEC-02, SEC-11, SEC-23, SEC-24 ve SEC-25'i uygula. Çalışma ağacı, build çıktısı ve erişilebilir Git geçmişini incele. Gerçek sırları çıktıya, rapora veya sohbete yazma; maskeli kimlik ve konum kullan. Tarama kapsamını ve eksik geçmişi belirt. Sızıntı varsa iptal/değiştirme ve bağlı servis güncelleme planını oluştur. Kapsam dahilindeki güvenli düzeltmeleri tamamla; canlı anahtar iptali veya geçmiş yeniden yazımı için gerekli yetki ve geri dönüş planını değerlendir. Dosyadan silmeyi anahtar iptali olarak sunma.

## 7. Yalnız inceleme

> Ayaz10 Proje Güvenliği Standardına göre yalnız inceleme yap. Kaynak kodu, yapılandırma veya dış sistemde değişiklik yapma. 27 kontrolün her biri için bulgu, kanıt, uygulanabilirlik ve önerilen testi yaz. Çalıştırabildiğin salt okunur kontrolleri kapsamı içinde uygula. Mevcut kısıtlar nedeniyle doğrulanamayan noktaları açıkça belirt. Uygulamış veya düzeltmiş gibi rapor verme.

## 8. Değişiklik sonrası kısa kontrol

> Bu değişikliğin etkilediği güven sınırlarını belirle. İlgili SEC kontrollerini yeniden değerlendir ve önceki kanıtların yeni sürüm için hâlâ geçerli olup olmadığını kaydet. Kritik davranış değiştiyse olumsuz senaryoyu ve normal akışı tekrar test et. İlgisiz alanları gerekçesiz baştan tarama; tam yayın incelemesi istenmişse 27 maddenin tamamının durumunu kontrol et.
