# CLAUDE-1.mp4 — bağımsız görsel gözlem denetimi

## Kapsam ve doğruluk sınırı

- Kaynak: kullanıcı eki `CLAUDE-1.mp4`.
- Süre: 51,433 saniye. Video: 576 × 1024, 30 FPS, H.264. Ses kanalı: AAC, 44,1 kHz, stereo.
- Görsel inceleme: bütün süre boyunca 0,5 saniye aralıklarla çıkarılan 103 kare tek tek temas sayfalarından incelendi; hızlı geçen metinler 5,4, 27,0, 38,4 ve 39,9 saniyelerinden ayrıca doğrulandı.
- Bu rapor **görsel metin ve animasyonların dökümüdür**. Ses kanalı bulunduğu teknik olarak doğrulanmıştır; ses ayrı olarak dinlenmemiş/transkribe edilmemiştir. Bu nedenle bu dosyaya “tam ses transkripti” denmemelidir.
- Kare zamanları yaklaşık referanstır; 2 FPS örnekleme sahne sınırlarında yaklaşık ±0,25 saniye farklılık gösterebilir. Ondalık tek-kare doğrulama zamanları doğrudan istenen video konumundan alındı.
- Video gerçek bir IDE veya terminal kaydı değildir. 27 maddelik güvenlik önerilerini açıklayan hareketli grafiklerden oluşur. Hiçbir gerçek repo adresi veya yazılım kurulum komutu gösterilmez.

## 27 maddenin eksiksiz görsel dökümü

Aşağıdaki başlıklar videodaki ifadeleridir. Açıklama sütunu ekranda gösterilen somut örnekleri kaydeder; genel güvenlik bilgisi eklemez.

| No | Görüldüğü yaklaşık zaman | Videodaki başlık | Ekrandaki örnek / kanıt |
|---|---|---|---|
| 01 | 00:04–00:05,6 | Sağlam kimlik doğrulama kur. | `/giris` ekranı, e-posta ve şifre alanları, sunucu kontrolü, “Şifre hash'i”, “Oturum açık”. Tam başlık 00:05,4'te doğrulandı. |
| 02 | 00:05,6–00:06,9 | API anahtarlarını gizle. | `APP.JS · TARAYICIDA ÇALIŞIR`, `fetch('/api/hava')`, istemcide `const KEY = "sk_live_9f2c…"` örneği; gizli anahtar sunucudaki “Gizli kasa”ya taşınıyor, sunucu üçüncü taraf Hava API'ye bağlanıyor. Gösterilen anahtar kısaltılmış örnek. |
| 03 | 00:07–00:08,8 | Veritabanımı güvenli hale getir. | Ana olarak giriş yapılmış; Ana'ya ait sipariş #18 kabul, Ben'e ait sipariş #22 reddediliyor. “Yalnız sahibi” ve “Erişim reddedildi”. Somut tema kayıt sahipliği ve kullanıcılar arası veri erişimi. |
| 04 | 00:08,9–00:10,3 | HTTPS'i zorunlu kıl. | `http://uygulaman.com` ve “Güvenli değil” etiketinden `https://uygulaman.com` ve “Bağlantı şifreli” etiketine geçiş. |
| 05 | 00:10,4–00:11,4 | Şifreleri hash'le. | Örnek şifre `sifre123`, `Argon2id` etiketi; veritabanında hash saklanması gösteriliyor. Hash'in tamamı okunur/verilmiş değil. |
| 06 | 00:11,5–00:12,8 | Formları sunucuda doğrula. | Mağaza sipariş formunda `adet: -3`; sunucu kuralı `adet: 1 - 10`; `POST adet: -3` reddediliyor. |
| 07 | 00:12,9–00:14,2 | XSS'e karşı koruma ekle. | Yorum içinde `<script>` etiketi; önce “Kod olarak çalışırdı”; ardından “Çıktıyı kodla” ve yorumda etiketin düz metin olarak görünmesi. |
| 08 | 00:14,3–00:16,2 | Şüpheli hareketleri kaydet, izle. | Canlı etkinlik kaydı; başarılı/başarısız girişler ve sipariş; “2 sn'de 4 hatalı giriş · uyarı gönderildi” örneği. |
| 09 | 00:16,3–00:17,8 | Yönetim yollarına erişimi kısıtla. | `GET /yonetim`; Ben kullanıcı, Ana yönetici. Kullanıcının erişimi reddediliyor, yönetici için “Rol doğrulandı”. |
| 10 | 00:17,9–00:19,3 | Parametreli sorgular kullan. | `SELECT * FROM siparisler WHERE ad = ?`; kullanıcı girdisi “ne yazılırsa”; “Yapı sabit” ve “Sadece veri olarak işlendi”. |
| 11 | 00:19,4–00:20,8 | Ortam değişkenlerini kontrol et. | `PUBLIC_APP_NAME`, `PUBLIC_TEMA` herkese açık; `ODEME_GIZLI`, `DATABASE_URL` sunucu tarafında. “İstemci paketi · Herkes okuyabilir” ve “Sadece sunucu · Asla gönderilmez”. |
| 12 | 00:20,9–00:21,9 | İstek sınırı koy. | `GET /api/urunler`, örnek limit saniyede 5; “429 · yavaşla”. Değer yalnızca görsel örnek. |
| 13 | 00:22–00:22,9 | CORS erişimini kısıtla. | `uygulaman.com` bilinen kaynak; `baska-site.com` bilinmeyen kaynak. “CORS politikası · Tarayıcı okur”, `allow-origin: uygulaman.com`, bilinmeyen kaynak için “Tarayıcı engelledi”. Bu metin gerçek eksiksiz HTTP header sözdizimi değil. |
| 14 | 00:23–00:24,3 | Güvenlik başlıklarını ekle. | `Content-Security-Policy`, `Strict-Transport-Security`, `X-Frame-Options: DENY`; başka sitenin iframe'e alma girişimi reddediliyor. |
| 15 | 00:24,4–00:25,7 | Oturum çerezlerini güvene al. | `Secure · yalnız HTTPS`, `HttpOnly · script okuyamaz`, `SameSite=Lax · sitende kalır`. Son ifade basitleştirilmiş görsel açıklama; uygulanırken teknik sınırları ayrıca anlatılmalı. |
| 16 | 00:25,8–00:27,2 | CSRF koruması ekle. | E-posta değiştirme formunda jeton; başka sitede jetonsuz gizli form ve `POST /eposta`; sunucuda jeton kontrolü, “Sahte istek reddedildi”. Tam başlık 00:27,0'da doğrulandı. |
| 17 | 00:27,3–00:28,8 | Şifre sıfırlama linklerini süreli yap. | “Yeni şifre belirle”, “15 dk geçerli”; süre dolunca link “SÜRESİ DOLDU” durumuna geçiyor. 15 dakika örnek, evrensel süre olarak dayatılmamalı. |
| 18 | 00:28,9–00:30,8 | Yüklemelerde türü, boyutu sınırla. | `fatura.exe` reddediliyor, `foto.jpg · 2 MB` kabul; “Görsel · en fazla 10 MB”, “Tür / Boyut / İçerik” kontrol alanları. Başlık tür/boyut derken animasyon ayrıca içerik kontrolü gösteriyor. |
| 19 | 00:30,9–00:32,3 | Fiyatları ve ödemeleri doğrula. | Seramik saksı katalog ₺49,00; tarayıcıdan fiyat ₺1,00'a değiştiriliyor. Sunucu gönderileni katalogla karşılaştırıyor: “Fiyat uyuşmuyor: reddedildi”. Ödeme webhook'u ayrıca 26–27. maddelerde gösteriliyor. |
| 20 | 00:32,4–00:33,8 | Yayında debug modunu kapat. | Debug açıkken `orders.py satır 42'de hata`, `DB_HOST = db.internal:5432`, maskeli `SECRET_KEY`, `/srv/app/config/settings.py`. Yayın modunda genel hata ve referans kodu, “İç kayıtları sadece ekip görür”. |
| 21 | 00:33,9–00:35,6 | Açığı olan bağımlılıkları güncelle. | Örnek paket ağacı: `ui-kit 4.2.0`, `image-lib 2.1.3`, `date-fmt 3.0.1`, `old-slider 1.0.3`, `auth-kit 5.1.0`, `csv-tools 0.9.2`. `image-lib 2.1.3` “Bilinen açık var”; sonra `2.1.4 yamalı`. Bunlar temsili isim/sürümler; gerçek açık araştırması gibi sunulmamalı. |
| 22 | 00:35,7–00:37,2 | Kullanılmayan paketleri kaldır. | Önceki örnek paket ağacından gereksiz paketler kayboluyor; kalan `ui-kit`, `image-lib`, `auth-kit`. “Hâlâ derleniyor ve çalışıyor” kontrolü. |
| 23 | 00:37,3–00:38,6 | Açıkta kalan dosyaları bul. | Herkese açık dosyalar tablosunda `index.html`, `app.js` normal; `.env.yedek`, `db-yedek.sql`, `.git/config` açık. `.env.yedek` engelleniyor; `GET /.env.yedek → 404 · artık açık değil`. Tam başlık 00:38,4'te doğrulandı. |
| 24 | 00:38,7–00:40,0 | Git geçmişinde sızıntı ara. | Son `config.js` sürümünde anahtar yok; 3 hafta önceki “config ekle” commit'inde `API_KEY = "sk_demo_51f…"` örnek anahtar beliriyor. Tam başlık 00:39,9'da doğrulandı. |
| 25 | 00:40,1–00:42,1 | Sızan anahtarları iptal et, değiştir. | Eski anahtara “İPTAL EDİLDİ”; yeni anahtar sunucu gizli kasasına; `401 · eski anahtar reddedildi`. |
| 26 | 00:42,2–00:43,8 | Detaylı güvenlik incelemesi yap. | Kimlik, gizli anahtarlar, veri, ağ, ödemeler, dosyalar, girdiler, paketler etrafında inceleme. “Dikkat: ödeme webhook'u” örnek bulgusu. |
| 27 | 00:43,9–00:46,2 | Ve son olarak korumaları sına, raporla. | Giriş istek sınırı geçti; yönetim yolu kullanıcıyı engelliyor testi kaldı; ödeme webhook kontrolü test ediliyor. “Düzeltme: sunucuda rol kontrolü”. Ardından rapor: 2 bulgu, 1 düzeltildi/tekrar test, 1 hâlâ açık. Yönetim yolu tekrar test geçti; ödeme webhook'u açık/sıradaki adım. |

## Giriş ve kapanış

- 00:00–00:04: “Claude, vibe coding'le yaptığım uygulamaya hacker girsin istemiyorum. O yüzden lütfen…” fikri, Claude simgesi ve uygulama animasyonu.
- 00:46,3–00:51,4: “Yorumlara KALKAN yaz, yayına çıkmadan önceki tam güvenlik kitini DM'den göndereyim.” Üç kart gösteriliyor: kontrol listesi (27 madde), Claude prompt'ları (“Giriş akışımı incele…”, “Git geçmişimi tara…”), rapor şablonu (düzeltildi, açık, tekrar test).
- KALKAN bir sosyal medya yorum anahtar kelimesi/CTA; yazılım komutu veya kanıtlanmış mevcut repo adı değil.
- Reklam edilen tam kit, tam prompt metinleri ve indirilebilir rapor şablonu videonun içinde sunulmuyor. Bizim hazırlanacak rehber/skill bu görünür ilkelerin özgün uygulanabilir uyarlaması olmalı; “videodaki özgün gizli kiti elde ettik” denmemeli.

## Rehber yazımında korunacak ayrımlar

1. Videodan birebir elde edilen başlık ve örnekler ile bizim teknik genişletmemiz ayrı belirtilmeli.
2. Güvenli kimlik doğrulama ve kayıt sahipliği kontrolleri sunucuda yapılmalı; yalnızca UI buton gizlemek şeklinde aktarılmamalı.
3. Rate limit saniyede 5, parola sıfırlama 15 dakika, dosya 10 MB görsel örnekler; proje politikası gerektiren evrensel olmayan değerlerdir.
4. CORS bir tarayıcı okuma politikasıdır; kimlik doğrulama/erişim yetkisi yerine geçer gibi yazılmamalı.
5. SameSite=Lax'in “sitende kalır” ifadesi teknik açıklamayla düzeltilmeli; tüm çapraz site isteklerini engeller iddiası kullanılmamalı.
6. HSTS ve X-Frame-Options/CSP proje akışlarını etkileyebilir; doğrudan bütün alan adlarına sabit kural basılmamalı.
7. Paket isimleri/sürümleri ve API anahtarları gerçek talimat değil temsili örnekler.
8. Son raporda açık bulgu dürüstçe kalıyor; kit tüm riskleri sıfırlama garantisi vermez.

## Kaynak kimliği

Kaynak dosyanın SHA-256 değeri: `ee054b15f8a5be05833b6a53514ac68e3dacf52cf12ffd0fb326dc15683e294e`.

Video ve ara kareler dağıtım paketine eklenmedi; bu metin gözlem kaydını korur.
