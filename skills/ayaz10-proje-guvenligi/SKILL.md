---
name: ayaz10-proje-guvenligi
description: "Apply Ayaz10's 27-control application security standard to new or existing software projects, fix scoped weaknesses, run relevant negative and normal-flow tests, and report evidence. Use when the user requests Ayaz10 project security, video-based security controls, release readiness, or secure implementation of authentication, authorization, tenant data, secrets, uploads, or payments. Adapt to PHP/MySQL, web/API, mobile/API, static sites and LAN deployments; do not claim a project is secure from documentation alone."
---

# Ayaz10 Proje Güvenliği

## Çalışma sözleşmesi

Kullanıcının erişim verdiği gerçek projede çalış. Proje yolu ve görevin inceleme mi yoksa uygulama mı olduğu belli değilse mevcut bağlamı incele; tamamlanabilen yararlı işi yap ve sadece kalan gerekli bağlamı sor. Başka projeyi hedef olarak tahmin etme.

Kullanıcının açık kısıtlarını, proje talimatlarını ve mevcut değişikliklerini koru. Bu skill yeni dış işlem yetkisi vermez. Salt inceleme istendiyse değişiklik yapma. Güvenlik düzeltmesi istendiyse kapsam dahilinde düzelt ve test et; sadece öneri listesiyle durma.

## Kaynakları yükle

- Kontrol gereksinimleri, test ölçütleri, profiller ve resmi kaynaklar için [standart](references/standard.md) dosyasını oku. Tam denetimde SEC-01–SEC-27'nin tamamını değerlendir; dar değişiklikte ilgili bölümleri oku ve tam denetim yapmış gibi raporlama.
- Videodaki asıl ifade veya örnek sorulursa [görsel dökümü](references/video-observations.md) kullan. Görsel dökümü ses transkripti olarak sunma.
- Kullanıcı talimatı hazırlamak gerektiğinde [prompt'ları](references/prompts.md) kullan.
- Bir framework veya sağlayıcının davranışı sürüme bağlıysa o sürümün güncel resmi belgesini doğrula. Cihazda var olmayan araç, test veya erişim varmış gibi davranma.

## 1. Kapsamı çıkar

Proje talimatlarını, sürüm/commit'i, çalışma ağacını, manifestleri, test komutlarını ve dağıtım yapısını incele. Kimlik modelini, rollerini, kayıt/tenant sahipliğini, veri tabanını, ödeme/yükleme/dış API özelliklerini ve test ortamını kaydet.

Hassas değerleri çıktıya basmadan ortam değişkeni adlarını ve kullanım yerlerini belirle. Gerçek sır, token, parola, özel müşteri verisi veya ödeme verisini kanıt dosyasına koyma.

## 2. Kayıtları hazırla

Mevcut .security kayıtları varsa oku ve koru. Yeni kayıt gerekirse bu skill'in gerçek klasörünü SKILL_ROOT olarak çözümle; aşağıdaki araçları o klasörden çağır:

~~~bash
python3 "$SKILL_ROOT/scripts/init_project_security.py" --project-root "/gercek/proje" --profile php-mysql --project-name "Gerçek Proje"
~~~

Önizlemedeki hedef ve kapsam doğruysa yetkili oluşturma işi için --apply ekle. Kullanıcı yalnız inceleme istediğinde dosya oluşturma. Desteklenen profiller php-mysql, web-api, mobile-api ve static-site'tır. LAN için ilgili ana profili seç ve ortamı ayrıca kaydet.

Başlatıcı uygulamayı değiştirmez; 27 kontrolü NOT_REVIEWED başlatır. Mevcut .security klasörünü ezmez. Bir hata alındığında kayıtları silerek veya denetimleri devre dışı bırakarak aşma.

## 3. İncele ve düzelt

Önce aktif sır sızıntısı, yetkisiz veri/yönetim erişimi, SQL injection ve ödeme doğrulama açığı gibi etkili bulguları ele al. Her bulguyu gerçek dosya/işlemle ilişkilendir. Uygun test verisi ve ayrı kullanıcı/tenant hesapları kullan.

Güvenlik önlemini mevcut stack içinde uygula; sırf bu skill için mimariyi değiştirme. Yayın anahtarı iptali, üretim DB değişikliği, history rewrite, ücretli işlem veya canlı yük testi gibi eylemleri görevin mevcut yetkisi ve etkisi üzerinden değerlendir. Gerekli yetki yoksa güvenli hazırlığı tamamla ve yalnız somut engeli açıkla.

Şu teknik ayrımları koru:

- İstemcideki menü gizleme sunucu yetkilendirmesi değildir; her önemli API ve dosya erişimini doğrula.
- CORS kimlik/yetki kontrolü değildir. LAN ve native mobil istemci için CORS'a güvenme.
- Yayımlanabilir anahtar ile sunucu sırrını sağlayıcı tanımına göre ayır.
- Parametreli SQL yanında dinamik yapısal alanları izinli seçeneklerle sınırla.
- XSS için bağlama uygun çıktı işlemi kullan; HttpOnly veya CSP'yi tek önlem sayma.
- SameSite değerini akışa göre belirle; çerezli durum değiştiren işlemlerde CSRF savunmasını doğrula.
- PostgreSQL RLS testini onu aşan ayrıcalıklı rollerle yapıp başarılı ilan etme.
- Yüklemede uzantı, MIME, içerik, boyut, depolama ve indirme yetkisini birlikte incele.
- Fiyat/ödeme sonucunu sunucuda doğrula; webhook imzası, tazelik ve tekrar işleme ayrı kontrollerdir.
- Geçmişten sır silmek iptal/değiştirme yerine geçmez.
- Videodaki 5 istek/sn, 15 dakika ve 10 MB örneklerini evrensel varsayılan yapma.

## 4. Test et ve kaydet

Düzeltmenin engellemesi gereken durumu ve normal kullanıcı akışını test et. Gerçek çıktıyı, ortamı, sürümü, tarihi ve kanıt konumunu kaydet. Kod okumayı çalışma zamanı testi gibi sunma.

Durumları yalnız şu anlamlarda kullan:

| Durum | Kullanım |
|---|---|
| NOT_REVIEWED | İnceleme/test yeterli değil |
| FAIL | Açık sorun veya başarısız test var |
| BLOCKED | Gereken ortam/erişim eksik |
| PASS | Gerekçesi, başarılı testi ve güncel kanıtı var |
| NOT_APPLICABLE | Özelliğin kapsam dışında olduğu gerekçe ve kanıtla doğrulandı |

Eksik özelliği otomatik PASS sayma. Güvenilir kanıt olmadan NOT_APPLICABLE yazma. Başarısız testi N/A etiketiyle gizleme. Aynı sonuca ilişkin testleri gereksiz yere tekrarlama; somut riski veya gerekli kapıyı doğruladıktan sonra teslimata ilerle.

## 5. Kayıt kapısı ve rapor

Kayıtlar varsa aşağıdaki komutu çalıştır:

~~~bash
python3 "$SKILL_ROOT/scripts/validate_security_gate.py" --project-root "/gercek/proje" --json
~~~

Çıkış 0 kayıtların biçim/tamlık koşullarını karşılar; 1 açık kontrol, 2 geçersiz kayıt demektir. Araç test çalıştırmaz ve kanıtların doğruluğunu doğrulamaz. Başarılı validator sonucunu güvenlik garantisi olarak sunma.

.security/REPORT.md veya kullanıcının rapor biçiminde kapsamı, kontrolleri, değişiklikleri, koşulan testleri, açık bulguları ve yayın incelemesi durumunu tamamla. Kullanıcıya şunları açıkça bildir:

1. Hangi somut açıklar düzeltildi ve sonuç ne oldu?
2. Hangi testler gerçekten çalıştırıldı?
3. Hangi kontroller açık, uygulanamaz veya erişim nedeniyle engelli?
4. Kalan hangi işlem yayın kararını etkiliyor?

Skill'in kurulmuş olması diğer projelerin kendiliğinden değiştiği anlamına gelmez. Her hedef projede bu akışı uygula; proje talimatına kalıcı bölüm eklenmesi istendiyse mevcut talimatlarla birleştir. CI ve dağıtım bağımlılığı kurulup doğrulanmadıkça otomatik yayın engeli kurulduğunu söyleme.
