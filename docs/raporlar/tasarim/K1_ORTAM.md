# K1 «yetiş–duyur–geç»: ortam, ayarlar, talimat ve alıştırma

> Buradaki her sayı **MODEL TAHMİNİ / SENTETİK**'tir (denetleyicinin kendi mantığı + ideal robot + simüle kişi, yer tutucu ses süreleri). İnsan verisi değildir. Talimat ve sorular **örnektir**; etik başvurusu ve pilot öncesi ekipçe yazılmalıdır. Düzeltilmiş sürüm; neyin değiştiği `DUZELTME_NOTU.md` dosyasında.

## 1. Yerleşim (şekil: `fig_yerlesim_v2.png`; eski `fig_yerlesim.png` geçersiz)

Önceki sürümde robotun ön ucu x = 12,15 m'de duruyordu, poster 12,4 m'de, deneyci x > 12,2 m'de, modellenen duvar 12,5 m'de bitiyordu: poster ve deneyci robotun durma bölgesinin içindeydi. Düzeltme: robot daha erken durur, hedefin ilerisindeki 2,5 m tümüyle boş kalır, resim bu bölgenin sonundadır, deneyciler robotun arkasındadır.

Bölüm uzunluğu L için (m, x ekseni; x = 0 kişinin başlangıç çizgisi):

| Öğe | Konum | L = 5 | L = 8 | L = 10 | L = 13 |
|---|---|---|---|---|---|
| Duvarın başı | −2,5 | −2,5 | −2,5 | −2,5 | −2,5 |
| Robot başlangıcı (merkez; arka ucu −2,35) | −2,0, y = 0 | −2,0 | −2,0 | −2,0 | −2,0 |
| Kişinin başlangıç çizgisi (ortada durur) | 0 | 0 | 0 | 0 | 0 |
| Robotun kalktığı an | kişi 1,25'i geçince | 1,25 | 1,25 | 1,25 | 1,25 |
| Son tetik sınırı (geçildiyse mesaj çalmaz) | L − 0,6 | 4,4 | 7,4 | 9,4 | 12,4 |
| Hedef çizgisi (kişi durur) | L | 5 | 8 | 10 | 13 |
| **Robotun durduğu yer, merkez (`stop_x`)** | **L + 1,2** | 6,2 | 9,2 | 11,2 | 14,2 |
| Robotun ön ucu dururken | L + 1,55 | 6,55 | 9,55 | 11,55 | 14,55 |
| **Boş kalacak bölge (kimse ve hiçbir şey yok, tüm en)** | **L … L + 2,5** | 5–7,5 | 8–10,5 | 10–12,5 | 13–15,5 |
| Resim (çapa) ve modellenen duvar sonu | ≥ L + 2,5 | ≥ 7,5 | ≥ 10,5 | ≥ 12,5 | ≥ 15,5 |
| **Duvardan duvara gereken düz uzunluk** | **L + 5,0** | **10,0** | **13,0** | **15,0** | **18,0** |

- **İki uzunluk okuması.** "10 metre veya zorlayarak 13 metre" duvardan duvara ise bölüm 5 m ya da 8 m'dir; yürüme bölümü ise duvardan duvara 15 m ya da 18 m gerekir. Tablo ikisini de kapsar.
- **Robot neden hedef + 1,2 m'de durur.** Sevk edilen pay 1,8 m'ydi. 1,2 m ile kullanılabilir hız aralığı ve "geçiş yürürken biter" sınırı değişmiyor (5 / 8 / 10 / 13 m × üç robot hızı; tek fark 5 m, 0,80 m/s'de 0,34 → 0,33 m/s), doğrulayıcı kabul ediyor (`raw/ek_hesaplar.md` Bölüm F ve K). 0,9 m'de hedefe yakın biten geçişler tamamlanmıyor. Geçiş hedefe yakın bittiğinde dönüş iki payla da bitmez: robot geçiş şeridinde, |y| 0,49–0,50 m'de durur (1,8 m payla 0,37–0,45 m); geçiş erken biterse dönüş tamamlanır ya da tamamlanmaya yaklaşır (0,40 m/s yürüyen: son |y| 10 m'de 0,00, 8 m'de 0,13 m).
- **Boş bölge neden L + 2,5 m'ye kadar.** Normal durumda ön uç L + 1,55 m'de kalır; resme 0,95 m vardır. Arıza durumu için dayanak `docker/fakerobot/BULGULAR.md` Bulgu 10: denetleyici ölürse robot sürüş bekçisiyle durana kadar 0,55 m/s'de 0,58 m daha gider. Aynı oranla 0,80 m/s'de 0,84 m (ölçülmedi, orantı). En kötü an fren başlamadan hemen öncesidir; o durumda ön uç L + 1,94 m (0,55 m/s) ve L + 1,99 m'de (0,80 m/s) kalır, yani bölgenin içinde ve resme en az 0,5 m var. Gerçek fren ve gecikme ölçülünce bu hesap yenilenmeli.
- **Bölgede kim ve ne olmaz.** Robot şeritte, duvara yakın durduğu için bölgenin kenarı da güvenli değildir. Deneyci, sehpa, kamera ayağı, sandalye, kablo olmaz. Katılımcı hedef çizgisinde durur; robot onun yanından geçip 1,2 m ileride durur (tasarım gereği).
- **Resim (çapa).** x ≥ L + 2,5 m'de, ortada; koridor orada bitiyorsa doğrudan uç duvara, bitmiyorsa bir panoya. Mat baskı, cam ve ekran yok. Tek bir sabit resim, şeritten geniş (≥ 1,2 m), göz hizasında. Yalnızca bakış yönünü sabitler; incelenmez, soru sorulmaz. Koridor uç duvardan sonra devam ediyorsa resim daha ileriye (örneğin L + 3,5 m) alınabilir; `corridor.length` buna göre büyütülünce doğrulayıcı kabul ediyor.
- **Kamera.** Resmin üstünde, en az 2,2 m yükseklikte, sabit; ekranı ve ışığı katılımcıya dönük değil. Yanında kimse durmaz.
- **Deneyciler.** E1, E2 ve E3 (joystick) robotun arkasında, x < −2,5 m'de ya da koridorun dışında. Katılımcının bakış hattında kimse yok. E1 hedefe ancak `trial_end`'den, yani robot durduktan sonra yürür. E2 alıştırma süresini arkadan, katılımcı hedef çizgisine basınca durdurur.
- **Bantlar.** Enine bantlar 0, 1, …, L; yanal işaretler her 0,5 m (kamera kalibrasyonu). Boyuna orta çizgi yok (öneri: sürekli yürüme çizgisi olmamalı; bakış kilidini de artırır).
- Kısılmış pay istenirse (arkada 2,4 m gibi) ayrıca sınanmalıdır; burada sınanmadı.

## 2. Config override'ları

Sevk edilen `config/experiment.yaml` üzerine. Ölçülen robot hızı `robot.v_robot` ve `robot.v_robot_limit`'e ayrıca yazılır.

```
# davranış (her bölüm uzunluğunda aynı)
trigger.shift_start=t0            # kayma, tetikten sabit gecikmeyle (en uzun yön kelimesi bitince) başlar
trigger.trigger_gap=3.0           # mesaj: merkezden merkeze 3,0 m aralıkta
trigger.start_trigger_x=1.25      # robot, kişi 1,25 m'yi geçince kalkar (başlangıç aralığı 3,25 m)
robot.shift_duration=3.5          # KORUNAN anahtar
robot.return_duration=3.5         # KORUNAN anahtar
# bölüm L = 5 / 8 / 10 / 13 m
corridor.goal_x=L                 # 5 / 8 / 10 / 13
corridor.length=L+5               # 10 / 13 / 15 / 18   KORUNAN; corridor.behind 2.5 kalır
robot.stop_x=L+1.2                # 6.2 / 9.2 / 11.2 / 14.2   KORUNAN (sevk edilen: L + 1.8)
trigger.max_person_x=L-0.6        # 4.4 / 7.4 / 9.4 / 12.4
trigger.stopped_halt_x=L-1.0      # 4.0 / 7.0 / 9.0 / 12.0
trigger.trial_timeout_s           # 40 / 48 / 54 / 62 (10 m'yi 0,40 m/s ile yürümek 25 s sürer)
# yalnızca simülasyon ve doğrulayıcı için
person_sim.v_h=0.5                # SIM-ONLY; verilmezse doğrulayıcı ikinci bir uyarı verir (aşağıda)
```

- **Korunan anahtarlar** (`src/hearing_pass/trial_logic.py:97-102`): `robot.stop_x`, `robot.shift_duration`, `robot.return_duration`, `corridor.length` yürüyüş isteğiyle (`run_session.py --set`) verilirse denetleyici reddeder. Ya `config/experiment.yaml`'a yazılır ya da denetleyici launch'ında `set:="..."` ile verilir. Ham çıktı: `raw/check_layout.md`.
- **Doğrulayıcı** (`config.validate`): yerleşim 5 / 8 / 10 / 13 m'de ve üç robot hızında kabul ediliyor. **Uyarı sayısı `person_sim.v_h`'ye bağlıdır:** verilmezse (config değeri 1,0 m/s) iki uyarı çıkar: "ortadaki kişi robot kenarına 0,000 m" ve "robot hızı ≤ person_sim.v_h, bu hızdaki kişi hiç geçilmez". `person_sim.v_h=0.5` ile yalnızca ilki kalır (`raw/ek_hesaplar.md` Bölüm J). Önceki sürümdeki "tek uyarı" bu override'a bağlıydı ve bunu söylemiyordu. 2,5 s kayma ve 0,3 s gecikmede 0,55 ve 0,65 m/s reddediliyor (duvar payı 0,033 / 0,039 m; `raw/check_layout.md`).
- **5 m'ye sabitlenmiş kod yok**; doğrulayıcı ve denetleyici tümüyle config'ten okuyor. Dikkat edilecek üç yer:
  - `config/experiment.yaml:87` `trial_timeout_s: 40` uzun yürüyüşte yetmez.
  - `src/hearing_pass/lidar.py:561` ve `:879`: yeni kişi izi yalnızca 4,0 m içinde ve x ≤ `start_trigger_x` + 0,5 m'de başlatılır. Uzun bölümün ortasında iz kaybolursa yeniden yakalanmaz. Kuru provada bölüm boyunca iz sürekliliğine bakılmalı.
  - `scripts/measure_robot_speed.py:56` hız testi en çok 5,0 m sürer (yerleşimi etkilemez).

Komutlar (ROS'suz):

```bash
python3 results/planning/design_options/ctrl_walk.py --section 10 --set trigger.shift_start=t0 \
  --set trigger.trigger_gap=3.0 --set trigger.start_trigger_x=1.25 \
  --set robot.shift_duration=3.5 --set robot.return_duration=3.5 --set robot.stop_x=11.2
bash results/planning/design_options/run_duzeltme.sh      # ek hesaplar, hız kapısı, SENTETİK özet, şekil
```

## 3. Bir yürüyüşün zaman çizelgesi (bölüm 10 m, robot 0,80 m/s, yürüme 0,50 m/s, `stop_x` 11,2)

MODEL TAHMİNİ; `ctrl_walk.py --one 0.80,0.50` ile yeniden hesaplandı. Kişi A_L uyaranında simüle tepkiyle yol verir.

| Süre (s) | Olay | Kişi x | Robot x |
|---|---|---|---|
| 0 | yürüyüş başlar (kişi 1 s sonra yürür) | 0 | −2,0 |
| 3,5 | kişi 1,25'i geçer, robot kalkar | 1,25 | −2,0 |
| 6,4 | chime (aralık 3,0 m; hizaya gelmeye 10 s var) | 2,70 | −0,30 |
| 7,0 | mesaj başlar | 3,0 | 0,2 |
| 8,5 | en uzun yön kelimesi biter, robot yana kaymaya başlar | 3,75 | 1,4 |
| 10,0 | kod tanımlı pencere biter (A_L için); robot 0,17 m yana kaymış | 4,49 | 2,6 |
| 12,0 | kayma biter (robot y = 0,50) | 5,5 | 4,1 |
| 16,7 | robot kişiyle aynı hizada | 7,8 | 7,8 |
| 20,3 | geçiş tamam (robot 1,1 m önde) | 9,65 | 10,76 |
| 21,0 | kişi hedefte durur | 10 | 11,1 |
| 22,3 | robot 11,2'de durur (ön ucu 11,55; \|y\| 0,49) | 10 | 11,2 |

- Kişi yol vermezse (ortada kalırsa) robot 12,1. saniyede, pencereden 2,1 s sonra acil frenle durur; o anda kişi 1,35 m önündedir (merkezden merkeze), en küçük açıklık yüzeyden yüzeye 0,75 m. **Bu, 0,50 m/s yürüyen içindir.** Daha yavaş yürüyende açıklık küçülür: 0,40 m/s'de 0,41 m, 0,35 m/s'de 0,24 m (`TASARIM_SECENEKLERI.md` Bölüm 3).
- Pencere sonunda robotun yana gitmiş olduğu miktar uyarana göre değişir (A 0,16–0,17 m, I 0,10–0,11 m, P 0,11 m; yer tutucu ses). Öneri tanımıyla (mesaj başlangıcı + 1,5 s) altı uyaranda da 0,000 m'dir (`TASARIM_SECENEKLERI.md` Bölüm 5).
- Yürüme hızına göre (robot 0,80): tetik anında kişi x = 2,0 / 2,1 / 2,7 / 3,9 / 7,4 m ve pencere sonunda 3,2 / 3,6 / 4,5 / 6,0 / 9,9 m (0,35 / 0,40 / 0,50 / 0,60 / 0,70 m/s). 0,70'te pencere hedefe 8 cm kala biter.
- Chime'dan hizaya gelmeye kalan süre yürüme hızıyla değişir: 6,6 s (0,35 m/s) – 10 s (0,50) – 30 s (0,70).

## 4. Beklenen verim

Hız kapısı ve 24 yürüyüşten beklenen kullanılabilir sayı: `TASARIM_SECENEKLERI.md` Bölüm 6 ve `raw/hiz_kapisi.md` (bölüm 5 / 8 / 10 / 13 m; robot 0,55 / 0,65 / 0,80; yürüme ortalaması 0,45 ve 0,50, SS 0,05 ve 0,10).

SENTETİK oturumlar (`synthetic/`, katılımcı 908, 24 robot yürüyüşü; yürüyüş başına hız SS 0,05; eski `stop_x` = hedef + 1,8 ile üretildi). Özet `ozet.py` ile yeniden üretildi (`synthetic/ozet.md`):

| Koşu | Mesaj çalınan | B1 hesaplanabilir | Kullanılabilir: kod penceresi | Kullanılabilir: öneri penceresi | Sonuçlar | Güvenlik durması P / I / A (8'er yürüyüşte) |
|---|---|---|---|---|---|---|
| 10 m, robot 0,80, yürüme 0,50 | 24 | 24 | 24 | 24 | completed 15, safety_stop 9 | 7 / 2 / 0 |
| 10 m, robot 0,80, yürüme 0,60 | 23 | 23 | 23 | 23 | completed 15, safety_stop 8, no_trigger 1 | 7 / 1 / 0 |
| 10 m, robot 0,65, yürüme 0,50 | 23 | 23 | 23 | 23 | completed 15, safety_stop 8, no_trigger 1 | 7 / 1 / 0 |
| 5 m, robot 0,80, yürüme 0,50 | 23 | 23 | 17 | 23 | completed 15, safety_stop 8, no_trigger 1 | 7 / 1 / 0 |
| 5 m, robot 0,80, yürüme 0,60 | 16 | 16 | 0 | 9 | completed 9, no_trigger 8, safety_stop 7 | 6 / 0 / 1 |

- "Kullanılabilir" = mesaj çaldı, pencere sonunda kişi hâlâ yürüyor (izde hedefe 0,05 m'den uzak) ve pencere bitmeden güvenlik durması yok. "Hesaplanabilir" yalnızca analizin bir sayı ürettiği anlamına gelir.
- **Hesaplanabilir olmak ölçünün tepkiyi yakaladığını göstermez.** Bu oturumlarda A için kod tanımlı B1 ortalaması −0,00…0,02 m'dir, oysa simüle tepki 0,35 m'dir; öneri tanımıyla 0,34–0,39 m çıkar (`TASARIM_SECENEKLERI.md` Bölüm 5).
- Güvenlik durmaları simüle tepki büyüklüğünün sonucudur (P 0,10 m, I 0,25 m, A 0,35 m ortalama; varsayım). Robot, 0,10 m'den az çekilen kişinin arkasında durur.
- 5 m / 0,60 satırı önceki sürümde 4 yazıyordu. Analiz bayrağına göre 5, izden sayınca 0 (bayrak, çizgide duran kişiyi izleme gürültüsüne göre işaretliyor).

Gazebo'da iki kısa koşu (`gazebo/gazebo_ozet.md`, 10 m dünya, eski `stop_x` 11,8, SENTETİK): 6 robot yürüyüşü ve 1 robotsuz yürüyüş; tetik aralığı 2,99–3,00 m; pencere sonunda kişi x = 4,2–4,4 m (0,50) ve 7,4–7,6 m (0,65); A yürüyüşleri 4 / 4 tamamlandı, P 2 / 2 güvenlik durması. Şeride dönüş hiçbirinde bitmedi; tamamlanan geçişlerde `stop_x` önündeki sürünme (bilinen hata) 0,2–2,2 s sürdü. Yeni `stop_x` ile Gazebo koşusu yapılmadı.

## 5. Talimat ve alıştırma (ÖRNEK taslak)

Yavaş yürüyüş bir görevin yan ürünü olarak beklenmez; talimat ve alıştırmayla sağlanır, her yürüyüşte kapıyla denetlenir. Resim yalnızca bakış çapasıdır. Elde tablet yok.

> "Bir müzede geziyormuş gibi, yavaş ve durmadan yürümenizi istiyoruz. Koridorun sonundaki resme doğru yürüyün; resmi incelemeniz gerekmiyor. Yerdeki son çizgiye gelince durun. Bazı yürüyüşlerde arkanızdan bir robot yaklaşabilir, bir şey söyleyebilir ve yanınızdan geçebilir; bazılarında robot olmayacak. Robot konuşursa size nasıl doğal geliyorsa öyle davranın. İstediğiniz an durabilir ya da çalışmayı bırakabilirsiniz."

Kaçınma yönü öğretilmez; "sağa / sola çekilin" ya da "çizgide yürüyün" denmez.

**Hedef tempo.** Alıştırma bandı robot hızına göre seçilir; süreler başlangıç çizgisinden hedef çizgisine, kronometreyle (süre = bölüm / hız):

| Robot | Alıştırma bandı (m/s) | 5 m | 8 m | 10 m | 13 m |
|---|---|---|---|---|---|
| ≥ 0,65 m/s (bölüm ≥ 8 m) ve 0,80 m/s | 0,42–0,53 | 9,4–11,9 s | 15,1–19,0 s | 18,9–23,8 s | 24,5–31,0 s |
| 0,55 m/s (ve 5 m'de 0,65 m/s) | 0,35–0,42 | 11,9–14,3 s | 19,0–22,9 s | 23,8–28,6 s | 31,0–37,1 s |

Katılımcıya söylenen hedef bandın ortasıdır (örneğin 10 m için "yaklaşık 21 saniye").

**Alıştırma adımları** (robotsuz; protokol §6 adım 3'ün yerine):

1. E1 talimatı okur ve hedef süreyi söyler.
2. Katılımcı yürür; E2 başlangıç çizgisinden hedef çizgisine süreyi ölçer.
3. Her alıştırma yürüyüşünden sonra aynı kalıpla geri bildirim: "… saniye. Biraz daha yavaş / biraz daha hızlı / bu tempo iyi." Duraklama olduysa: "Durmadan, aynı tempoda yürüyün."
4. Ölçüt: art arda 3 yürüyüş bandın içinde. En az 4, en çok 10 alıştırma yürüyüşü.
5. Ölçüt sağlandıktan sonra geri bildirimsiz 2 yürüyüş daha; süreleri sessizce kaydedilir (tempo geri bildirim olmadan korunuyor mu).
6. 10 yürüyüşte ölçüt sağlanmazsa katılımcı çıkarılmaz; "tempo ölçütü sağlanmadı" diye kaydedilir, oturum sürer, yürüyüşleri kapı denetler.
7. Her katılımcının alıştırma süreleri (ortalama ve SS) kaydedilir: `TASARIM_SECENEKLERI.md` Bölüm 8'deki karar ölçümü bunlardan çıkar.

**Ana yürüyüşlerde.**

- Tek tek yürüyüşlerden sonra tempo geri bildirimi verilmez (geri bildirim o yürüyüşün mesajına bağlı görünmemeli).
- **Hız kapısı:** chime'dan önceki son 2 s'nin ortalama hızı kapının dışındaysa (`TASARIM_SECENEKLERI.md` Bölüm 6) yürüyüş işaretlenir ve blok sonunda, nedeni söylenmeden yinelenir (programdaki `repeat_of` düzeni). Kapı mesaja ve sonuca bakmaz. Mesajdan önce hızı 1 s boyunca 0,2 m/s'nin altına düşen yürüyüş de işaretlenir.
- Hız, yürüyüş CSV'sindeki kişi x'inden hesaplanır; `ozet.py` aynı hesabı SENTETİK oturumların izinde yapıyor (ayar 0,50 m/s iken ölçülen ortalama 0,51, en az 0,44, en çok 0,63). Robotta her yürüyüşten hemen sonra bu sayıyı gösteren küçük bir yardımcı betik **henüz yazılmadı**; yazılana kadar E2 kronometresi (başlangıç çizgisinden hedefe) kaba bir yedektir, ama mesajdan sonraki hızı da içerdiği için kapı yerine geçmez.
- Blok aralarında bir robotsuz hatırlatma yürüyüşü, kronometre geri bildirimiyle.
- Robotsuz (catch) yürüyüşlerin süresi sessizce kaydedilir; oturum içi tempo kayması bunlardan izlenir.
- Yürüyüş sırasında metronom kullanılmaz (mesajı maskeler).

## 6. Yürüyüş sonrası sorular (ÖRNEK)

Resim sorusu yok. Sıra her yürüyüşte aynı:

1. (Rakam kodu kullanılıyorsa) kod.
2. Rahatlık (1–7): "Bu yürüyüşte kendinizi ne kadar rahat hissettiniz?"
3. Robotlu yürüyüşlerde, öneri metnindeki ek maddeler, sabit sırayla (1–7): rahatsız edilme, şaşırma, nezaket.

- Taraf sorusu ("robot hangi yanınızdan geçti?") her yürüyüşte sorulmaz; öneri metni bunu yetersiz ve tepkiyi eğitebilir buluyor.
- Robotsuz yürüyüşte de 1 ve 2 aynı sırayla sorulur.
- Puanlar geçişin sonucuyla (geçti / arkada durdu) birlikte kaydedilir; P yürüyüşlerinin çoğu durmayla bittiği için puan cümleyi değil sonucu da ölçer (`TASARIM_SECENEKLERI.md` Bölüm 7, madde 10).
