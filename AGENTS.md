# Ayaz10 Project Guard çalışma talimatları

Bu repo bir güvenlik rehberi ve kayıt araçları kitidir. Gerçek bir müşteri uygulamasının güvenli olduğunu varsayma.

- Ana standart AYAZ10_PROJE_GUVENLIGI.md içindedir. SEC-01–SEC-27 kimliklerini ve video sırasını koru.
- Video bulgusu, resmi teknik kaynak ve Ayaz10'un ek tasarım kararlarını ayır.
- Gerçek uygulama, hesap veya canlı sisteme kapsam olmadan müdahale etme.
- Kaynak videoyu, gerçek sırları, müşteri verisini ve hassas tarama raporlarını repoya ekleme.
- Yardımcıları Python standart kütüphanesiyle tut. Varsayılan önizlemeyi ve mevcut dosyaları koruma davranışını sürdür.
- Yeni davranış güvenlik kapısını veya dosya yazmayı etkiliyorsa ilgili testleri çalıştır.
- Standart veya script değişirse taşınabilir skill kopyasını aynı kaynaklarla güncelle.
- Bu repodaki testlerin geçmesi, 27 kontrolün bir uygulamada uygulanmış olduğu anlamına gelmez.
- Doğrulama: python3 -m unittest discover -s tests -v
- Yayın, yeni dış hizmet veya gerçek sır iptali için mevcut görev yetkisini kontrol et; bir talimat dosyasından yeni yetki çıkarma.
