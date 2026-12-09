# Düzeltme notu (2026-12-09)

Bağımsız denetimin 12 maddesi için `TASARIM_SECENEKLERI.md` ve `K1_ORTAM.md` dosyalarında neyin değiştiği. Sayılar MODEL TAHMİNİ / SENTETİK'tir; hepsi `raw/ek_hesaplar.md`, `raw/hiz_kapisi.md` ve `synthetic/ozet.md` dosyalarından okunmuştur (`bash run_duzeltme.sh` ile yeniden üretilir).

| # | Hata | Düzeltme | Yer |
|---|---|---|---|
| 1 | "Açıklık 0,41 m'nin altına inmiyor" | Yanlıştı. Kullanılabilir aralıkta, yol vermeyen kişide en küçük açıklık 0,80 m/s robotta 0,23–0,24 m (0,35 m/s yürüyen; 5 m'de 0,53 m/s'de de). 0,65 m/s robotta 0,60–0,61, 0,55'te 0,66–0,74 m. "Yürüyen kişide bu olmuyor" cümlesi de silindi. 0,80 m/s robot için kapının alt sınırı 0,40 m/s önerildi | TASARIM §3, §6(a) |
| 2 | K1'de "mesajlar doğru" | Tablo hücresi "kişinin yol vermesine bağlı" oldu; K1 ile A1 karşılaştırması eklendi (I yalnızca kişi ≥ 0,10 m çekilirse doğru) | TASARIM §2 |
| 3 | "K1, H1 ve H2'yi sınar: evet" | H1 koşullu, H2 önerideki anlamıyla hayır. K1'in söyleyebildikleri ve söyleyemedikleri yazıldı. Engellemeyen geçiş için: koridor ≥ 2,00 m (ofset 0,625) ya da kişinin başlangıç çizgisi 0,15 m kaydırılır; 1,95 m ve 0,10–0,12 m kayma yetmiyor | TASARIM §4 |
| 4 | "B1 kullanılabilir 24 / 24" | Bu yalnızca "hesaplanabilir" demekti. A için kod tanımlı B1 ortalaması 0,01 m, simüle tepki 0,35 m; öneri tanımıyla 0,35 m. Tablolar iki tanımla yeniden verildi | TASARIM §5, K1_ORTAM §4 |
| 5 | K3 "24 / 24" ve "uyarı süresi 4,4 s" | Çekilmeyen kişide 12 ayarın 10'unda durma kod penceresinin içinde. 4,4 s yalnızca 0,80 m/s'de; 0,55 m/s'de 5,5–6,4 s. 0,16 m açıklık satırı açıkça yazıldı. 0,55 m/s için tek temiz ayar: aralık 3,5 m, kayma chime anında | TASARIM §8 |
| 6 | Robot hareketi mesaja göre değişiyor | Pencere sonunda robotun yana gittiği miktar: A 0,16–0,17, I 0,10–0,11, P 0,11 m (yer tutucu). Öneri penceresiyle hepsi 0,000 m, uzunluk maliyeti yok. Kod penceresi korunursa geç kayma: aralık 3,5 m ile yaklaşık 1 m, 4,0 m ile 2–3 m daha uzun bölüm | TASARIM §5 |
| 7 | "Geçiş yürürken biter ≤ 0,50" = varsayılan ortalama | Açıkça yazıldı: 10 m'de ortalama 0,50 ile 16 I/A geçişinin 8,6'sı yürürken biter, kalanı hedefte durmuş kişinin yanında; 8 m'de 2,9; 5 m'de hiç | TASARIM §3, `raw/hiz_kapisi.md` (c) |
| 8 | Uyarı süresi yürüme hızıyla değişiyor | 0,80 m/s robotta 6,6 s (0,35 m/s) – 10 s (0,50) – 30 s (0,70); sonuçları ve üç seçenek yazıldı; önerideki 3–5 s K1'de tutturulamaz | TASARIM §3 |
| 9 | Koridor sonu çakışması (robot ön ucu 12,15; poster 12,4; deneyci > 12,2) | Yeniden tasarlandı: `stop_x` = hedef + 1,2 m (ön uç L + 1,55), L … L + 2,5 m tümüyle boş, resim ≥ L + 2,5 m'de, deneyciler robotun arkasında, kamera resmin üstünde. Kullanılabilir aralık değişmiyor. Yeni şekil | K1_ORTAM §1, §2, `fig_yerlesim_v2.png` |
| 10 | Karşıdaki resim incelenemez | Görev sadeleşti: "müzede gibi, yavaş ve durmadan" talimatı, kronometreli alıştırma, resim yalnızca çapa, tablet yok, resim sorusu yok. Eklendi: (a) hız kapısı 5 / 8 / 10 / 13 m × 0,55 / 0,65 / 0,80; (b) 24'ten beklenen sayı, ortalama 0,45 / 0,50 × SS 0,05 / 0,10; (c) alıştırma adımları | TASARIM §6, K1_ORTAM §5, §6 |
| 11 | Kayıt hataları | `ozet.py` eklendi, `synthetic/ozet.json` ondan yeniden üretildi. 5 m / 0,60 satırı: eski 4; analiz bayrağıyla 5; izden sayınca 0 (bayrak çizgide duran kişide gürültüye bağlı). Doğrulayıcı `person_sim.v_h` verilmezse 2, `=0.5` ile 1 uyarı verir; belgeye yazıldı | TASARIM §5, K1_ORTAM §2, §4 |
| 12 | Uzunluk belirsizliği | İki okuma özet tablosunda eşit ağırlıkta (duvardan duvara 10 / 13 m → bölüm 5 / 8 m; yürüme bölümü 10 / 13 m → duvardan duvara 15 / 18 m). Bütün ana tablolara 8 m sütunu eklendi | TASARIM kısa sonuç, §2, §3, §6; K1_ORTAM §1 |

**Eklenen:** denetimin saydığı 14 karıştırıcı, her biri somut önlemle (TASARIM §7).

**Öneri:** K1 hâlâ ilk tercih, ama koşullu: robot ≥ 0,65 m/s, bölüm ≥ 8 m (duvardan duvara ≥ 13 m), ölçülen yürüme hızıyla 24'te en az 20 kullanılabilir yürüyüş, "engellemeyen geçiş" iddiasından vazgeçme (ya da ≥ 2,00 m koridor), analizin öneri tanımına geçmesi. Bugünkü 0,55 m/s robotla K1 çalışmaz (24'ten 2–13); o durumda K3 (TASARIM §8).

**Düzeltilemeyenler:**

- Türkçe ses kayıtları yok; Türkçe süreler varsayımdır, yer tutucu seste yön kelimesinin başlangıcı işaretli değildir.
- Yeni `stop_x` (hedef + 1,2 m) ile Gazebo koşusu ve sentetik oturum yapılmadı; sentetik oturumlar eski `stop_x` ile üretilmişti.
- Koridor sonundaki arıza payı ölçüm değil orantıdır (0,55 m/s'de ölçülen 0,58 m'den).
- `fig_verim_bolum.png` ve `fig_zaman_cizelgesi.png` yenilenmedi; ilk sürümün betikleri değiştirilmedi.
- Robotta yürüyüş başına hızı gösteren yardımcı betik yazılmadı.
- Talimatla yürüme hızı ve onarım sonrası robot hızı ölçülmedi; bütün verim sayıları hız dağılımı varsayımına dayanır.
