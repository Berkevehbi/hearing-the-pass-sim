# Hearing the Pass: bu robot ve bu koridorla hangi deney yapılabilir?

Tarih: 2026-12-09 (düzeltilmiş sürüm) · Dal `feat/real-robot-experiment` · Depoda izlenen hiçbir dosya değişmedi; her şey `results/planning/design_options/` altında.

> **Buradaki her sayı MODEL TAHMİNİ ya da SENTETİK'tir.** Kaynak: robottaki denetleyicinin kendi mantığı (`PassStateMachine`) + ideal robot + simüle kişi, yer tutucu ses süreleri; iki kısa Gazebo koşusu. İnsanlar hakkında bulgu değildir. Talimatla yavaş yürüme hızı ve onarım sonrası robot hızı **ölçülmedi**.
>
> Bu sürüm, bağımsız denetimin bulduğu 12 hatayı düzeltir; neyin değiştiği `DUZELTME_NOTU.md` dosyasındadır. Sayıların ham kaynağı: `raw/ek_hesaplar.md`, `raw/hiz_kapisi.md`, `synthetic/ozet.md`, `raw/scan*_summary.md`, `raw/k3_duran_kisi.md`.

## Kısa sonuç

- **K1 «yetiş–duyur–geç» hâlâ ilk tercih, ama koşullu.** Üç ölçüm tutarsa çalışır: robot en az 0,65 m/s (tercihen 0,80), yürüme bölümü en az 8 m, ve talimatla yürüme hızı kapının içinde kalıyor (aşağıdaki tablo). **Bugün ölçülen 0,55 m/s robotla K1 çalışmaz** (24 yürüyüşten beklenen kullanılabilir sayı 2–13); o durumda yedek K3'e geçilir.
- **K1 «engellemeyen geçiş» değildir ve öyle sunulamaz.** 1,75 m koridorda ortada yürüyen kişi robotun kenarına 0,000 m kalır; kişi en az 0,10 m çekilmezse robot arkasında acil frenle durur. Çalışma "dar koridorda arkadan gelen robotun yol istemesi" olur. Geçişin engellemeyen olması için koridor en az 2,00 m olmalı (Bölüm 4).
- **Uzunluk iki biçimde okunabilir ve ikisi de eşit olasıdır** ("koridor 10 metre veya zorlayarak 13 metre"):

| Okuma | Yürüme bölümü | Robot 0,80: kapı / 24'ten | Robot 0,65: kapı / 24'ten | Robot 0,55: kapı / 24'ten | Geçiş yürürken biter (0,80) |
|---|---|---|---|---|---|
| 10 m duvardan duvara | 5 m | 0,35–0,53 / 18,2 | ≤ 0,48 / 9,2 | ≤ 0,43 / 2,3 | ≤ 0,34 (pratikte hiç) |
| 13 m duvardan duvara | 8 m | 0,35–0,66 / 24,0 | ≤ 0,55 / 20,7 | ≤ 0,45 / 4,4 | ≤ 0,45 |
| 10 m yürüme bölümü (15 m duvardan duvara) | 10 m | 0,35–0,70 / 24,0 | ≤ 0,55 / 20,7 | ≤ 0,45 / 4,4 | ≤ 0,50 |
| 13 m yürüme bölümü (18 m duvardan duvara) | 13 m | 0,35–0,70 / 24,0 | ≤ 0,55 / 20,7 | ≤ 0,45 / 4,4 | ≤ 0,55 |

  Kapı = mesajdan önceki yürüme hızı (m/s) bu aralığın dışındaysa yürüyüş yinelenir. "24'ten" = yürüme hızı ortalama 0,50, SS 0,05 m/s **varsayımıyla** beklenen kullanılabilir yürüyüş; diğer varsayımlar Bölüm 6'da.
- **Asıl kazanç 5 m'den 8 m'ye geçişte.** 8 m ile 10 m arasındaki fark küçük (0,80 m/s robotta üst sınır 0,66 → 0,70); 13 m, 10 m'ye yalnızca "geçiş yürürken biter" sınırında 0,05 m/s ekler.
- **Müze görevi sadeleşti:** "bir müzede gibi, yavaş ve durmadan yürüyün" talimatı, kronometreli alıştırma, yürüyüş başına hız kapısı; resim yalnızca bakış çapası, elde tablet yok, resim sorusu yok (Bölüm 6).
- **Önce ölçülecek üç şey:** onarım sonrası robot hızı, duvardan duvara düz uzunluk, talimatla yürüme hızının ortalaması ve yürüyüşler arası SS'si. Geçiş kuralı Bölüm 8'de.

## 1. Adaylar

Ortak sınırlar: robot en çok 0,80 m/s (bugün ölçülen ~0,55), koridor 1,75 m, robot 0,70 × 0,45 m, kişi 0,275 m yarıçap, önde 0,8 m korunan bölge, yana kayma 2,5–3,5 s. Ses zamanlaması (yer tutucu): chime → mesaj 0,6 s, yön kelimesi en geç 1,47 s'de biter, pencere 1,5 s; yani chime'dan kod tanımlı pencerenin sonuna en çok 3,57 s.

- **K1 Yetiş–duyur–geç.** Robot kişi 1,25 m'yi geçince kalkar, 3,0 m aralıkta konuşur, en uzun yön kelimesi bitene kadar tam arkada kalır, sonra yana kayar. **Kişi en az 0,10 m çekilirse geçer; çekilmezse arkasında acil frenle durur** (0,80 m/s robot, 10 m: pencere bittikten 1,3–5,0 s sonra).
- **A1 Duyur ve dur.** Robot konuşur, mesaj bitince durur, geçiş hiç yok. I ("Sağınızdan geçiyorum") her yürüyüşte yanlış çıkar. Önerilmez; K1 ile dürüst karşılaştırma Bölüm 2'de.
- **A2 Duyur–kay–takip.** K1 gibi, ama kişi yol vermezse robot acil fren yerine 1,7 m geride onun hızına iner. Güvenlik katmanına dokunan yeni kod ister.
- **B Tam sollama** (bugünkü tasarım + yavaş yürüme). Kayma chime anında başlar, aralık 2,5 m.
- **K3 Duran kişiyi geçme.** Kişi bir işarette ayakta durur; robot 4 m arkadan gelir, konuşur, yanından geçer. Öneri metninin son çare olarak andığı tasarım.
- **K5 Yuvarlanan başlangıç.** Robot daha geriden, kişi yürümeye başlamadan kalkar. Mesaj kişinin ilk adımlarına (x = 0,1–1,5 m) düşer; yeni kod ve robotun arkasında ≥ 4,3 m yer ister.
- **E2 Kalkışta duyur.** Robot 2,75 m arkada durur, kalkarken konuşur. Her uzunlukta mesaj çalar; ama chime anında robot neredeyse duruyordur.

## 2. Karşılaştırma

"Çalışan hız" = mesaj çalıyor, kod tanımlı pencere kişi yürürken ve güvenlik durmasından önce bitiyor, robot gerçekten yaklaşıyor (≥ 0,10 m/s). Tarama 0,30 m/s'den başlar; "≤" ile yazılan aralıkların alt ucu taramanın alt sınırıdır. "24'ten" = yürüme hızı N(0,50; 0,06) m/s **varsayımıyla** beklenen kullanılabilir yürüyüş.

| Aday | Çalışan yürüme hızı, robot 0,80 (5 / 8 / 10 / 13 m) | Robot 0,55 (5 / 8 / 10 / 13 m) | 24'ten, robot 0,80 (5 / 8 / 10 / 13 m) | Geçiş yürürken biter, robot 0,80 (5 / 8 / 10 / 13 m) | Mesaj doğru mu | Yeni kod |
|---|---|---|---|---|---|---|
| **K1** | 0,35–0,53 / –0,66 / –0,70 / –0,70 | ≤ 0,43 / 0,45 / 0,45 / 0,45 | 17,2 / 23,8 / 23,9 / 23,9 | ≤ 0,34 / 0,45 / 0,50 / 0,55 | **kişinin yol vermesine bağlı** (aşağıda) | yok |
| A1 | K1 ile aynı | aynı | aynı | hiç | I hiçbir zaman; A'nın isteği boşa çıkar | küçük |
| A2 | K1 ile aynı | aynı | aynı | K1 ile aynı | kişinin yol vermesine bağlı | orta, güvenlik katmanı |
| B | 0,46–0,52 / –0,64 / –0,68 / –0,70 | ≤ 0,41 / 0,45 / 0,45 / 0,45 | 10,4 / 18,4 / 18,5 / 18,6 | ≤ 0,36 / 0,47 / 0,52 / 0,56 | kişinin yol vermesine bağlı; taraf sözden önce sızar | yok |
| K3 | yürüme yok | yürüme yok | mesaj 24 / 24 çalar; kullanılabilirlik pencere tanımına ve kişinin çekilmesine bağlı (Bölüm 8) | kişi durur | kişinin yol vermesine bağlı | yok (yerleşim) |
| K5 | ≤ 0,70 / 0,70 / 0,70 / 0,70 | ≤ 0,45 | (0,40–0,70 ızgarasında hepsi kullanılabilir) | 0,40 / ≤ 0,50 / 0,55 / 0,60 | kişinin yol vermesine bağlı | orta |
| E2 | ≤ 0,70 her uzunlukta | ≤ 0,45 | 24,0 / 24,0 / 24,0 / 24,0 | ≤ 0,38 / 0,49 / 0,53 / 0,58 | kısmen: robot konuşurken yaklaşmıyor | yok |

Robot 0,65 m/s için K1: ≤ 0,48 / 0,55 / 0,55 / 0,55; 24'ten 9,6 / 19,7 / 19,7 / 19,7; geçiş yürürken biter: hiç / ≤ 0,37 / 0,41 / 0,45. K5 satırı ayrı bir kinematik modeldendir (0,05 m/s adım; 8 m dahil `raw/ek_hesaplar.md` Bölüm I), diğer satırlar denetleyici mantığından.

**K1'de mesajın doğruluğu koşulludur.** "Sağınızdan geçiyorum" yalnızca kişi en az 0,10 m çekilirse doğru çıkar; çekilmezse robot arkasında durur ve cümle yanlış olur. SENTETİK K1 oturumlarında (simüle tepki: I ortalama 0,25 m, P 0,10 m rastgele yön, A 0,35 m; bunlar varsayım, insan değil) I yürüyüşlerinin 8'de 1–2'si, P yürüyüşlerinin 8'de 6–7'si güvenlik durmasıyla bitti; A yürüyüşleri 10 m oturumlarında 8'de 0 (`synthetic/ozet.md`). A1 ile dürüst karşılaştırma:

| | K1 | A1 (reddedildi) |
|---|---|---|
| I cümlesi | kişi çekilirse doğru, çekilmezse yanlış; doğruluğu katılımcının kendi tepkisi belirler | her yürüyüşte yanlış |
| Robot kişinin arkasında durur mu | evet, çekilmeyen herkeste; acil frenle (1,5 m/s²) | evet, herkeste; normal frenle, öngörülebilir |
| Katılımcı ne öğrenir | "çekilmezsem durur, çekilirsem geçer" | "ne derse desin durur" |
| Sonuç | I örtük bir yol isteğine dönüşür; sonraki yürüyüşler öğrenilmiş bir kuralı da ölçer | mesaj anlamsızlaşır |

Yani K1'in A1'e üstünlüğü "mesajlar doğru" olması değil, çekilen kişi için duyurulan geçişin gerçekten olmasıdır. Bedeli, yanıtın sonucu belirlemesidir (Bölüm 4 ve 7).

Hangi hipotez, hangi kayıtla sınanır:

| Aday | H1 (I ile A, erken yanal hareket) | H2 (yön bilgisi ile P, şeride girme) | RQ3 (maliyet, tekrar) | Kaybedilen |
|---|---|---|---|---|
| K1, A2 | **koşullu**: ölçülür, ama "itaat gerekmez" koşulu yok; I ile A farkı "örtük istek ile açık istek" farkıdır | **önerideki anlamıyla hayır**: ortadaki kişi baştan robotun yolunun kenarındadır; ölçülen şey "yolu boşalttı mı", yani uyumdur | evet, ama puanlar geçişin sonucuyla (durma / geçme) karışır | engellemeyen geçiş iddiası; öneriyle ortak 3–5 s uyarı süresi; yürüyen kişiyi geçme anı her yürüyüşte yok |
| B | K1 gibi; ayrıca robotun kayması pencerenin içinde | K1 gibi | evet | sözün etkisini robot hareketinden ayırmak |
| A1 | ilk yürüyüşlerde; sonra anlam değişir | hayır | bozulur | mesajın inandırıcılığı |
| K3 | başka soru: duran kişinin tepkisi | K1 gibi (koridor aynı) | evet | "yürürken" kısmı; yürüyen verilerle birleştirilemez |
| E2 | K1 gibi; "yaklaşan robot" koşulu zayıf | K1 gibi | evet | kalkış sesiyle chime çakışır |

## 3. Uzunluk neyi çözer, neyi çözmez

**Daha uzun bölümün kaldırdıkları (K1, robot 0,80):**

- Mesajın hiç çalmaması ya da pencerenin hedefte bitmesi: üst hız sınırı 5 m'de 0,53, 8 m'de 0,66, 10 m'de 0,70 m/s. 0,55 ve 0,65 m/s robotta sınırı 6–7 m'den sonra bölüm değil, yaklaşma hızı koyar (0,45 ve 0,55 m/s).
- Tetik anında kişi x = 2,0 / 2,1 / 2,7 / 3,9 / 7,4 m (0,35 / 0,40 / 0,50 / 0,60 / 0,70 m/s), pencere sonunda 3,2 / 3,6 / 4,5 / 6,0 / 9,9 m.
- Kaymayı chime anında başlatma zorunluluğu; ama "pencere içinde robot hareketi yok" denemez (Bölüm 5).

**Kaldırmadıkları:**

- **Yol vermeyen kişiye yaklaşma mesafesi.** Önceki sürümdeki "10 m'de 0,41 m'nin altına inmiyor" cümlesi yanlıştı. Kullanılabilir hız aralığının tamamında, yol vermeyen kişide en küçük robot–kişi açıklığı (yüzeyden yüzeye):

| Bölüm | Robot 0,55 | Robot 0,65 | Robot 0,80 |
|---|---|---|---|
| 5 m | 0,66 | 0,60 | **0,23** (0,53 m/s'de; ayrıca 0,35–0,36 ve 0,52) |
| 8 m | 0,66 | 0,61 | **0,24** (0,35 m/s'de) |
| 10 m | 0,68 | 0,61 | **0,24** (0,35 m/s'de) |
| 13 m | 0,74 | 0,61 | **0,24** (0,35 m/s'de) |

  0,80 m/s robotta açıklık yavaş yürüyende küçülür: 0,235 m (0,35 m/s), 0,259 (0,36), 0,302 (0,37), 0,326 (0,38), 0,364 (0,39), 0,409 (0,40), 0,61 (0,45), 0,75–0,76 (0,50–0,60), 0,55 (0,65–0,70). Neden: korunan bölge robotla birlikte döner; robot yana kayarken burnu dönük olduğundan ortadaki kişi bölgeye geç girer. Önceki sürümdeki "yürüyen kişide bu olmuyor" cümlesi de yanlıştı. Az çekilen kişide (simüle P ve I tepkisi) robot geçerken açıklık 0,13–0,20 m'ye iner (`raw/ek_hesaplar.md` Bölüm A).
- **Geçişin yürürken bitmesi.** 0,80 m/s robotta sınır 10 m'de 0,50, 8 m'de 0,45, 5 m'de 0,34 m/s. 10 m'deki sınır varsayılan ortalama hızın tam üstündedir: ortalama 0,50 m/s ise yol verilen I/A geçişlerinin yaklaşık yarısı **hedefte yeni durmuş bir kişinin yanında** biter (16'dan 8,6'sı yürürken biter, SS 0,05; SS 0,10 ile 7,3). Ortalama 0,45 ise 16'dan 13,5'i yürürken biter. 8 m'de ortalama 0,50 ile 16'dan 2,9, ortalama 0,45 ile 8,4; 5 m'de hiçbiri (`raw/hiz_kapisi.md`). Geçişe ait ölçüler (açıklık, tamamlanma) bu yüzden iki ayrı durumun karışımıdır ve ayrı raporlanmalıdır.
- **Uyarı süresi ve aciliyet yürüme hızıyla birlikte değişir.** Aralık sabit 3,0 m olduğundan chime anında "hizaya gelmeye kalan süre" yaklaşma hızına bağlıdır: 0,80 m/s robotta 6,6 s (0,35 m/s yürüyen) ile 30 s (0,70) arasında; 0,50 m/s'de 10 s. 0,65 ve 0,55 m/s robotta kullanılabilir aralıkta 8,5–30 s ve 12–30 s; yaklaşma hızı şartı (≥ 0,10 m/s) kaldırılırsa 60 s'ye çıkar. Öneri herkese ortak 3–5 s istiyor. Sonuçları: (1) yavaş yürüyen katılımcı daha acil bir uyaran alır, yani mesaj etkisi kişiler arası hız farkıyla ve oturum içi hız kaymasıyla karışır; (2) 10–30 s'lik süre "hemen çekil" baskısı yaratmaz, 1,5 s'lik pencere tepkinin küçük bir kısmını yakalayabilir; (3) robot uzun süre duyulur biçimde arkada kalır. Seçenekler: hız kapısını daraltmak (0,45–0,55 m/s → 8,5–12 s); chime anındaki yaklaşma hızını modele ortalanmış kovaryat olarak koymak; K3 (süre yürüme hızından bağımsız). 3–5 s'yi K1'de tutturmak mümkün değil: 0,3 m/s yaklaşma hızıyla 4 s, 1,2 m merkez aralığı demektir ve korunan bölge 1,425 m'de başlar (aritmetik).
- **Yaklaşma hızı.** Yürüme hızı robot hızından en az 0,10 m/s düşük olmalı. Normal yürüyüş (~1,0 m/s) hiçbir adayda olmaz.
- **Koridorun eni** (Bölüm 4).
- **Şeride dönüş.** Robot geçiş şeridinde, duvara yakın durur (son |y| 0,37–0,50 m; Gazebo'da 4 geçişin 4'ünde dönüş bitmedi).
- **Yeni yükler.** Yürüyüş süresi 0,50 m/s'de 16,8 s'den (5 m) 20,6 s'ye (8 m) ve 23,2 s'ye (10 m) çıkar; geri dönüş yolu da uzar. Tek telefon kamerası 10 m'yi aynı doğrulukla görmez.

## 4. K1 neyi iddia edebilir, neyi edemez

Öneri metni "engellemeyen geçiş"i şöyle tanımlar: kişi düz devam ederse robot yolunu tamamlayabilir, yönergeye uymak çarpışmadan kaçınmak için gerekli değildir; "kişinin yol vermesini gerektiren dar geçit başka bir çalışmadır". K1'de bu koşul sağlanmaz: geçiş ofseti 0,50 m, robot yarı eni 0,225 m, kişi yarıçapı 0,275 m → ortadaki kişi robotun kenarına 0,000 m; denetleyici 0,10 m yan pay ister.

**K1 ile söylenebilecekler:**

- Yol vermenin gerektiği dar bir koridorda, talimatla yavaş yürüyen kişinin, arkadan yaklaşan robotun üç cümlesine verdiği erken yanal tepki (büyüklük, yön, gecikme).
- Cümleye göre geçişin sonucu (geçti / arkada durdu), tepkinin bir sonucu olarak, betimsel.
- Öznel puanlar, geçişin sonucuyla birlikte raporlanarak.

**Söylenemeyecekler:**

- "Engellemeyen sollama sırasında" ifadesi ve önerideki "daha büyük kaçınma daha güvenli sayılmaz" çerçevesi: burada daha büyük kaçınma robotun geçebilmesinin koşuludur.
- H2 önerideki biçimiyle: önerinin tanımıyla (insan zarfı robotun süpürdüğü yola girer) ortadaki kişi baştan sınırdadır, herhangi bir tamponla ihlal oranı %100'e yakın başlar ve ölçülen şey "yolu boşalttı mı" olur. Koddaki tanımla (kişi merkezi şeride girdi mi) ise taban sıfıra yakındır (beş sentetik oturumda mesaj başına 0,00–0,12). İki tanım da yön bilgisinin değerini ölçmez.
- "Niyet bildirimi ile eylem isteği" karşıtlığının saf hâli: bu geometride I pratikte örtük bir yol isteğidir.
- Saf, öğrenilmemiş tepki: katılımcı birkaç yürüyüşte "çekilmezsem durur" kuralını öğrenebilir. İlk karşılaşmalar ayrı raporlanmalı, maruziyet sırası modele girmeli.

**Geçişi engellemeyen yapan ölçüler** (denetleyici mantığıyla sınandı; kişi hiç yana gitmez, 5 tohum; `raw/ek_hesaplar.md` Bölüm E):

| Çözüm | Ayar | Sonuç (kişi ortada kalır) |
|---|---|---|
| Daha geniş koridor, duvar payı bugünkü 0,15 m | **2,00 m**, ofset 0,625 | 5 / 5 geçiş tamam, en küçük açıklık 0,10 m, doğrulayıcı uyarısız |
| Aynı, 5 cm salınım payıyla | **2,05 m**, ofset 0,65 | 5 / 5, açıklık 0,13 m; 0,55 ve 0,65 m/s robotta da 5 / 5 |
| Sınırda | 1,95 m, ofset 0,60 (yan pay tam 0,100) | 0 / 5: robot durur, açıklık 0,08–0,09 m'ye iner |
| Duvar payını 0,10 m'ye indirmek | 1,90 m, ofset 0,625 | 5 / 5, ama doğrulayıcı duvar payı uyarısı verir (0,074 < 0,08 m) |
| 1,75 m'de kişinin başlangıç çizgisini kaydırmak | kişi geçiş tarafının tersine **0,15 m** kaymış çizgide | 5 / 5, açıklık 0,13 m; 0,12 m kayma 2 / 5, 0,10 m kayma 0 / 5 |

- Statik formül (önerideki W ≥ w_h + 2(w_r + c_h + c_w); 0,55 + 2(0,45 + 0,10 + c_w)) duvar payı 0,08 m için 1,81 m, 0,15 m için 1,95 m verir; simülasyonda 1,95 m sınırda kaldığından pratik değer 2,00–2,05 m'dir.
- Başlangıç çizgisini kaydırma, geçiş tarafını önceden belli eder: taraf dengesi ve "robot hangi yandan geçecek" bilgisinin sözle verilmesi kaybolur. Yalnızca tek taraflı bir tasarımda kullanılabilir.
- 0,10 m yüzey açıklığı denetleyicinin alt sınırıdır, rahat bir geçiş mesafesi değildir. Önerideki c_h için örneğin 0,30 m istenirse formül 2,35 m verir (aritmetik).
- Koridor değişmeyecekse dürüst yol, çalışmanın adını ve iddiasını değiştirmektir (Bölüm 9, soru 2).

## 5. Ölçü tanımı: "hesaplanabilir" kullanılabilir demek değildir

**B1 koddaki tanımla tepkiyi kaçırıyor.** Önceki sürümdeki "B1 kullanılabilir 24 / 24" yalnızca "analiz bir sayı üretti" demekti. Kod, taban olarak yön kelimesinin **sonundaki** tek bir örneği alır; simüle kişi o ana kadar tepkisinin çoğunu vermiştir. Aynı SENTETİK oturumlar, iki tanımla (`ozet.py`, `synthetic/ozet.md`; 10 m, robot 0,80, yürüme 0,50):

| Mesaj | Simüle tepki (uzağa, ort.) | B1, kod tanımı | Taban anına kadar zaten gidilen | B1, öneri tanımı |
|---|---|---|---|---|
| P | −0,06 m (rastgele yön) | −0,01 m | −0,05 m | −0,07 m |
| I | 0,18 m | 0,06 m | 0,12 m | 0,19 m |
| A | 0,35 m | **0,01 m** | 0,35 m | **0,35 m** |

Öneri tanımı burada: taban = chime öncesi [−0,75; −0,25] s ortalaması, pencere = mesaj başlangıcı + 1,5 s (yön kelimesi cümlenin başında varsayımıyla; yer tutucu seste kelime başlangıcı işaretli değil). Kod tanımıyla A < I çıkar, yani sıralama bile tersine döner. Diğer dört oturumda da aynı: A için kod tanımı −0,00…0,02 m, öneri tanımı 0,34–0,39 m. Bu, insanlar hakkında bir şey söylemez; yalnızca kod tanımının hızlı tepkiyi tabana gömdüğünü gösterir. **Analiz öneri tanımına geçirilmeden hiçbir tasarımda B1 yorumlanamaz.**

Aynı oturumlarda "pencere kişi yürürken bitti mi" sayımı da düzeltildi. Analizdeki `past_goal_at_b1_end` bayrağı `x > goal_x` der; simüle kişi tam çizgide durduğundan bayrağı izleme gürültüsü belirler. İzden doğrudan (hedefe 0,05 m'den uzak mı) sayınca:

| Koşu | Mesaj çalınan | B1 hesaplanabilir | Pencere sonunda hâlâ yürüyor ve durma yok: kod penceresi | Öneri penceresi |
|---|---|---|---|---|
| 10 m, robot 0,80, yürüme 0,50 | 24 | 24 | 24 | 24 |
| 10 m, robot 0,80, yürüme 0,60 | 23 | 23 | 23 | 23 |
| 10 m, robot 0,65, yürüme 0,50 | 23 | 23 | 23 | 23 |
| 5 m, robot 0,80, yürüme 0,50 | 23 | 23 | 17 | 23 |
| 5 m, robot 0,80, yürüme 0,60 | 16 | 16 | **0** | 9 |

5 m / 0,60 satırı önceki sürümde 4 yazıyordu; bayrağa göre 5 (16 − 11), bunlardan biri pencere içinde güvenlik durması; izden sayınca 0.

**Robotun hareketi mesajlar arasında aynı değildir** (kod tanımlı pencerede). `shift_start=t0` kaymayı tetikten sabit bir gecikmeyle, uyaran kümesindeki en uzun kelime sonuna göre başlatır; pencere ise her uyaranın kendi kelime sonuna göre kapanır. Pencere kapanırken robotun yana gitmiş olduğu miktar (yürüme 0,50 m/s; üç robot hızında ±0,01 m içinde aynı):

| Uyaran | Yer tutucu sesle | Türkçe cümlelerle (süreler VARSAYIM: yön kelimesi başta, I 0,65 s, A 0,60 s, P cümle sonu 1,60 s) |
|---|---|---|
| A_L / A_R | 0,17 / 0,16 m | 0,01 m |
| I_L / I_R | 0,10 / 0,11 m | 0,01 m |
| P | 0,11 m | 0,17 m |

Bu bir **mesaj × robot hareketi karışmasıdır**: pencere içinde robotun yana hareketi ve motor sesi mesaja göre farklıdır; Türkçe cümlelerle fark P ile I/A arasında toplanır (0,17'ye karşı 0,01 m). İki çıkış var:

1. **Öneri penceresi** (mesaj başlangıcı + 1,5 s): pencere sonunda robot altı uyaranın hepsinde 0,000 m yandadır; bölüm uzunluğuna maliyeti yoktur. Koşul: kayma mesaj başlangıcından en az 1,5 s sonra başlamalı (yer tutucuda 1,47 s, yani sınırda; gerçek kayıtlarla `shift_start` sayı olarak verilmeli).
2. **Geç kayma**, kod penceresi korunacaksa: kayma en uzun pencere kapandıktan sonra başlar (`trigger.shift_start=2.97`). Maliyeti (`raw/ek_hesaplar.md` Bölüm C): aralık 3,5 m ile aynı sınırlara ulaşmak için **yaklaşık 1 m daha uzun bölüm** (0,80 m/s robotta üst sınır 0,70'e 10 yerine 11 m'de, "geçiş yürürken biter ≤ 0,50" 10 yerine 11 m'de, ≤ 0,45 8 yerine 9 m'de); yol vermeyen kişide en küçük açıklık 8 m'de 0,16 m'ye, 5 m'de 0,09 m'ye iner. Aralık 4,0 m ile açıklık 0,23 m'de kalır ama maliyet **2–3 m** olur (0,70'e 12 m'de, ≤ 0,50'ye 13 m'de). Aralık 3,0 m ile uzunluk maliyeti yok, ama açıklık 0,10–0,12 m'ye iner; önerilmez.

## 6. Müze görevi: sade talimat, alıştırma, hız kapısı

Önceki sürüm "karşıdaki resmi inceleyerek yürümek doğal olarak yavaşlatır" diyordu; bu sınanmamış bir iddiaydı ve geometriyle çelişiyordu: tetik ve pencere sırasında kişi x = 2–6 m'dedir, resim 8–10 m ileridedir, ayrıntı seçilemez. Literatür raporları da görsel ikincil görevlerin yürümeyi 0,5 m/s'ye indirmediğini (telefonla 0,9–1,3 m/s) ve "müze temposu 0,5 m/s" için kanıt bulunmadığını söylüyor (`results/planning/reports/`). Ekibin yeni tercihiyle görev şöyle kurulur:

- **Yavaşlık talimat ve alıştırmayla sağlanır**, görevin yan ürünü olarak beklenmez: "Bir müzede geziyormuş gibi, yavaş ve durmadan yürüyün."
- **Resim yalnızca bakış çapasıdır**: koridorun sonunda, ortada, mat baskı; incelenmez, hakkında soru sorulmaz. Elde tablet yok.
- Dikkat yükü isteniyorsa öneri metnindeki rakam kodu kalır (bakış gerektirmez, uzaklıktan bağımsızdır, kodda zaten var). Ekip kararı (Bölüm 9, soru 4).

**(a) Yürüyüş başına hız kapısı** (`raw/hiz_kapisi.md`). Mesajdan önceki yürüme hızı aralığın dışındaysa yürüyüş işaretlenir ve blok sonunda yinelenir. Kapı yalnızca mesajdan **önceki** hıza bakar; mesajdan sonraki hız bir sonuçtur, ona göre eleme yapılmaz.

| Bölüm | Robot 0,55 | Robot 0,65 | Robot 0,80 | Robot 0,80, açıklık kapısı (öneri) |
|---|---|---|---|---|
| 5 m | > 0,43 | > 0,48 | > 0,53 ya da < 0,35 | 0,40–0,50 |
| 8 m | > 0,45 | > 0,55 | > 0,66 ya da < 0,35 | 0,40–0,66 |
| 10 m | > 0,45 | > 0,55 | > 0,70 ya da < 0,35 | 0,40–0,70 |
| 13 m | > 0,45 | > 0,55 | > 0,70 ya da < 0,35 | 0,40–0,70 |

"Açıklık kapısı", ayrıca yol vermeyen kişide açıklığın 0,40 m'nin altına inmediği aralıktır (0,55 ve 0,65 m/s robotta kapıyla aynıdır). 0,80 m/s robotta alt sınırın 0,35 yerine 0,40 alınmasını öneririm. Geçişin yürürken bitmesi de isteniyorsa üst sınır 0,80 m/s robotta 0,34 / 0,45 / 0,50 / 0,55 m/s'ye iner (5 / 8 / 10 / 13 m).

**(b) 24 yürüyüşten beklenen kullanılabilir sayı** (yürüyüş hızı N(ortalama, SS) **varsayımı**; parantez içinde açıklık kapısıyla):

| Bölüm | Robot | Ort. 0,45, SS 0,05 | Ort. 0,45, SS 0,10 | Ort. 0,50, SS 0,05 | Ort. 0,50, SS 0,10 |
|---|---|---|---|---|---|
| 5 m | 0,55 | 9,1 | 9,1 | 2,3 | 5,7 |
| 5 m | 0,65 | 18,2 | 13,8 | 9,2 | 10,1 |
| 5 m | 0,80 | 22,5 (17,5) | 15,7 (10,0) | 18,2 (12,5) | 13,8 (9,0) |
| 8 m | 0,55 | 12,9 | 11,0 | 4,4 | 7,3 |
| 8 m | 0,65 | 23,5 | 19,0 | 20,7 | 16,5 |
| 8 m | 0,80 | 23,6 (20,7) | 20,1 (16,6) | 24,0 (23,6) | 21,4 (19,3) |
| 10 m | 0,55 | 12,9 | 11,0 | 4,4 | 7,3 |
| 10 m | 0,65 | 23,5 | 19,0 | 20,7 | 16,5 |
| 10 m | 0,80 | 23,6 (20,7) | 20,3 (16,9) | 24,0 (23,6) | 22,1 (20,0) |
| 13 m | 0,55 | 12,9 | 11,0 | 4,4 | 7,3 |
| 13 m | 0,65 | 23,5 | 19,0 | 20,7 | 16,5 |
| 13 m | 0,80 | 23,6 (20,7) | 20,3 (16,9) | 24,0 (23,6) | 22,1 (20,0) |

Okuma: 0,55 m/s robotta hiçbir varsayımda 24'ün yarısından fazlası çıkmaz. 0,65 m/s robot, 8 m ve üstünde, ancak yürüyüşler arası SS 0,05 ise yeterlidir. 0,80 m/s robot 8 m ve üstünde SS 0,10'u da taşır. 5 m bölümde yalnızca 0,80 m/s robot ve ortalama 0,45, SS 0,05 birleşimi 20'nin üstündedir (açıklık kapısıyla o da 17,5'e iner).

**(c) Alıştırma**: `K1_ORTAM.md` Bölüm 5.

## 7. Denetimin bulduğu, önceki sürümde eksik kalan karıştırıcılar

| # | Karıştırıcı | Neden sorun | Somut önlem |
|---|---|---|---|
| 1 | Ortadaki karşı hedefe bakış kilidi | İnsan baktığı yere yürür; ortadaki tek hedef yana çekilmeyi bastırır, etkiyi küçültür ve mesajla etkileşebilir (A çizgiden ayrılmaya açık izin verir) | Çapa bir nokta değil, şeritten geniş (≥ 1,2 m) yatay bir resim; yerde orta çizgi yok; talimatta "çizgide yürüyün" yok; robotsuz yürüyüşlerde yanal sürüklenme ölçülür ve raporlanır |
| 2 | Parlak poster ya da ekranın robotu yansıtması | Arkadaki robot ve geçiş tarafı sözden önce görülür | Mat baskı, cam ve ekran yok; başlangıç çizgisinden bakılıp robotun hiçbir yüzeyde görünmediği kuru provada kontrol edilir; koridor sonundaki cam kapı ve pano örtülür |
| 3 | Resim sorularında sol/sağ içeriği | "Soldaki ev" gibi sorular bağımlı değişkeni (yön) hazırlar | Resim sorusu yok. Soru geri gelirse yön ve konum kelimesi içermez, resim yatay simetrik seçilir |
| 4 | Resim × koşul ataması | Her yürüyüşte başka resim, mesajla karışır | Tek, sabit çapa. Birden çok resim kullanılırsa resim × (mesaj × taraf) Latin karesiyle katılımcılar arasında dengelenir |
| 5 | Çift görev yükünün mesaja göre değişmesi | A eylem planı, I çıkarım ister, P hiçbirini; ikincil görev performansı mesajdan etkilenir | İkincil görev düşük ve sabit (rakam kodu ya da hiç); performansı bir sonuç olarak raporlanır, kovaryat ya da dikkat denetimi olarak kullanılmaz |
| 6 | Dikkat yükünün bakış uzaklığıyla, dolayısıyla yürüme hızıyla değişmesi | Hızlı yürüyen mesajı daha ileride (x = 2,0 ile 7,4 m arası) duyar; resme uzaklığı ve inceleme yükü farklıdır | İnceleme görevi yok; yük gerekiyorsa uzaklıktan bağımsız rakam kodu; tetik anındaki x modele kovaryat |
| 7 | Dur-kalk müze temposu | "Müze" kelimesi duraklamayı çağırır; duran kişide tetik gelmez ya da robot duran kişiye sokulur (açıklık 0,13–0,16 m) | Talimatta "yavaş ve durmadan"; alıştırmada duraklama geri bildirimi; mesajdan önce hızı 1 s boyunca 0,2 m/s altına düşen yürüyüş kapıdan geçmez |
| 8 | Robota verilen hız tepkisi | Motor sesini duyan kişi hızlanırsa yaklaşma hızı sıfırlanır (0,50 → 0,80), yavaşlarsa ikiye katlanır (0,50 → 0,20); uyarı süresi ve tetik yeri değişir | Kapı chime'dan önceki son 2 s'nin hızına uygulanır; robot kalkışı ile chime arasındaki hız değişimi ayrı bir sonuç olarak kaydedilir; chime anındaki yaklaşma hızı kovaryat; motor duyulabilirliği pilotta ölçülür |
| 9 | Yavaş yürüyüş salınımı ve tek örnekli taban | Yavaş yürüyüşte gövde salınımı büyür (kaynak raporda 0,7 m/s'de 6,99 cm, 1,6 m/s'de 3,85 cm); 1,5 s'lik pencere yaklaşık bir adım döngüsüdür ve salınımın rastgele bir evresini yakalar; tek örnekli taban aynı gürültüyü ikinci kez ekler | Taban en az bir tam adım döngüsünün ortalaması (süre pilotta belirlenir); uç nokta da aynı uzunlukta ortalama; her katılımcının robotsuz yürüyüşlerinden salınım tabanı ve önerideki "5 cm ve 200 ms" eşiği buna göre; hareket başlangıç gecikmesi ayrıca raporlanır |
| 10 | Koşul–sonuç öğrenmesi | P çoğunlukla acil durmayla (sentetik: 8'de 6–7), A geçişle biter; rahatlık ve nezaket puanları cümleyi değil sonucu ölçer | Puanlar sonuçla (geçti / durdu) birlikte ve sonuca göre ayrılmış raporlanır; ilk karşılaşma analizi; A2 (yumuşak takip) yazılırsa P acil frenle bitmez; bu karışma ön kayıtta yazılır |
| 11 | Uzun, duyulur takip evresi ve sessiz robotsuz yürüyüşler | Robot chime'dan 2,0–8,8 s önce kalkar, sonra 6,6–30 s arkada kalır; robotsuz yürüyüşte motor sesi yoktur, katılımcı birkaç saniyede hangi tür yürüyüş olduğunu anlar | Robotsuz yürüyüşler yalnızca yürüyüş tabanı sayılır, "beklenti denetimi" olarak sunulmaz; konuşma öncesi farkındalık ve baş çevirme kaydedilir (önerideki gibi); maskeleme gürültüsü eklenmez |
| 12 | Yürüyüş sonrası soru sırası | Sıra değişirse ya da taraf sorusu önce gelirse puanlar ve sonraki tepkiler etkilenir | Sabit sıra: (varsa) kod, rahatlık, üç ek madde; taraf sorusu her yürüyüşte sorulmaz (öneri de yetersiz ve eğitici buluyor); robotsuz yürüyüşte de aynı sırayla nötr maddeler |
| 13 | Deneyci ve kameranın bakış hattında olması | Katılımcı deneyciye bakar, onun bakışından ve duruşundan robotu ve tarafı okur | Hedefin ilerisinde kimse durmaz; E1, E2, E3 robotun arkasında; kamera çapanın üstünde, en az 2,2 m yükseklikte, ışığı ve ekranı kapalı (`K1_ORTAM.md` Bölüm 1) |
| 14 | Tetiğin yürüyüş başlangıcı geçişine düşmesi | 0,30–0,40 m/s yürüyenlerde chime ilk adımdan 5,3–6,8 s sonra, x = 1,8–2,7 m'de gelir; taban penceresi daha da erkendir | Kapının alt sınırı 0,40 m/s; ilk adımdan chime'a süre ve tetik x'i modele kovaryat. Robotu daha geç kaldırmak (`start_trigger_x=2.0`) chime'ı x = 3,3–4,7 m'ye ve ilk adımdan 9,1–9,4 s sonrasına iter (0,80 m/s robot), ama üst hız sınırını 8 m'de 0,66'dan 0,56'ya, 10 m'de 0,70'ten 0,62'ye indirir ve 5 m'de kullanılamaz; yalnızca bölüm ≥ 10 m ise düşünülmeli |

## 8. Öneri, yeniden değerlendirme

**K1 hâlâ ilk tercih mi? Evet, ama yalnızca aşağıdaki üç ölçüm tutarsa; bugünkü ölçümlerle hayır.**

Gerekçe: K1, araştırma sorusunun "yürüyen yaya" kısmını koruyan ve yeni kod istemeyen tek adaydır. Ama önceki sürümün verdiği güven fazlaydı. Düzeltmelerden sonra K1'in gerçek durumu:

- Engellemeyen geçiş değil; iddia "dar koridorda yol isteme"ye daralır (Bölüm 4).
- Mesajın doğruluğu ve geçişin sonucu katılımcının tepkisine bağlı (Bölüm 2).
- Uyarı süresi öneriden uzun ve yürüme hızına bağlı (Bölüm 3).
- Birincil ölçü ancak analiz öneri tanımına geçirilirse anlamlı (Bölüm 5).
- Bugünkü 0,55 m/s robotla 24 yürüyüşten 2–13'ü kullanılabilir (Bölüm 6).

**K1'e devam koşulları (hepsi ölçülerek):**

1. Onarımdan sonra robotun seyir hızı **≥ 0,65 m/s** (`scripts/measure_robot_speed.py`).
2. Yürüme bölümü **≥ 8 m**, yani duvardan duvara en az 13 m (`K1_ORTAM.md` Bölüm 1'deki yerleşimle).
3. Talimat ve alıştırmayla yürüme: en az 5 kişi × 5 yürüyüşte ölçülen ortalama ve yürüyüşler arası SS ile, Bölüm 6'daki kapıya göre beklenen kullanılabilir yürüyüş **24'te en az 20**. Varsayım tablosuna göre bu, 0,65 m/s robotta SS ≈ 0,05'i gerektirir; 0,80 m/s robot SS 0,10'u da taşır (açıklık kapısıyla 16,6–20,0'a iner).
4. Ekip ve danışman çalışmanın "engellemeyen geçiş" olmadığını kabul eder ya da en az 2,00 m genişliğinde bir koridor bulunur.
5. Analiz öneri tanımına (chime öncesi taban, kelime başlangıcı + 1,5 s) geçirilir.

**K3'e geçiş koşulları (herhangi biri):**

- Robot hızı 0,65 m/s'nin altında kalır.
- Düz uzunluk 13 m'den kısa (bölüm 8 m'den kısa) **ve** robot 0,80 m/s'ye çıkmıyor. Bölüm 5 m, robot 0,80 m/s ise K1 yalnızca "erken tepki" çalışması olarak yürür: beklenen kullanılabilir 18–22 (ortalama 0,50–0,45, SS 0,05), geçiş hemen her zaman hedefte durmuş kişinin yanında biter; geçişe ait hiçbir ölçü yorumlanmaz.
- Ölçülen yürüme hızıyla beklenen kullanılabilir yürüyüş 20'nin altında.

**Yedek K3, düzeltilmiş hâliyle.** Önceki sürümdeki "24 / 24" ve "uyarı süresi öneriye uyar" ifadeleri yanlıştı (`raw/k3_duran_kisi.md`, `raw/ek_hesaplar.md` Bölüm H):

- Mesaj 24 yürüyüşün 24'ünde çalar; ama belgenin kendi kullanılabilirlik kuralıyla (pencere bitmeden güvenlik durması yok) **çekilmeyen kişide 12 ayarın 10'unda durma kod tanımlı pencerenin içindedir**. P yürüyüşlerinin çoğu bu durumdadır. Öneri penceresiyle (2,10 s) 12 ayarın yalnızca 1'inde.
- Çekilen kişide geçiş 12 ayarın 10'unda tamamlanır; ikisinde (aralık 3,0 m, kayma t0, robot 0,65 ve 0,80) kişi çekildiği hâlde robot durur.
- Uyarı süresi yalnızca 0,80 m/s robotta 3,8–4,4 s'dir. **0,55 m/s robotta 5,5 s (aralık 3,0 m) ve 6,4 s (3,5 m).** 0,55 m/s'de 4,0–4,5 s için aralık 2,2–2,5 m gerekir; o zaman kayma t0'da ise robot çekilen kişide bile 1,4–1,9 s'de durur, kayma chime anında ise çekilmeyen kişiye 0,12–0,22 m'ye kadar sokulur.
- 0,55 m/s, aralık 3,5 m, kayma t0 satırında çekilmeyen kişide açıklık **0,16 m**'ye iner (dönen korunan bölge).
- Bugünkü 0,55 m/s robot için tek temiz ayar: **aralık 3,5 m, kayma chime anında** (çekilen kişide geçiş tamam, açıklık 0,30 m; çekilmeyende durma chime'dan 4,0 s sonra, yani pencereden sonra, açıklık 0,68 m; uyarı süresi 6,4 s). Bedeli: robot yön kelimesinden önce yana kaymaya başlar, taraf sözden önce sızabilir.
- K3 de 1,75 m koridorda engellemeyen geçiş değildir; yürüyen verilerle birleştirilemez; başlık ve soru değişir. Artısı: hız kapısı, uzunluk ve yürüyüş salınımı sorunları kalkar; uyarı süresi herkese aynıdır.

Karar için üç saha ölçümü (değişmedi): robot hızı; düz uzunluk ve o uzunlukta kişi izinin sürekliliği; talimatla yürüme hızı.

## 9. Protokol ve kodda değişmesi gerekenler, açık sorular

- Analiz: B1 tabanı ve penceresi öneri tanımına; `past_goal_at_b1_end` yerine "pencere sonunda hedefe uzaklık" (bugünkü bayrak çizgide duran kişiyi gürültüye göre işaretler); pencere içinde durma "uç nokta gözlenmedi"; chime anındaki yaklaşma hızı, tetik x'i ve maruziyet sırası kovaryat.
- Config: `K1_ORTAM.md` Bölüm 2. Protokol §3.1, §5, §6, §7: bölüm uzunluğu, koridor sonu, talimat, alıştırma, hız kapısı, soru sırası.
- Robota çıkmadan önce: dönen korunan bölge (yavaş yürüyen ve duran kişide açıklık 0,13–0,24 m); `stop_x` önünde sürünme (Gazebo'da 0,2–2,2 s); `docker/fakerobot/BULGULAR.md` bulguları 1–7.
- Öneri ile kod arasındaki diğer farklar duruyor (`results/planning/PROPOSAL_KOD_FARKLARI.md`).

Ekibe sorular:

1. "10 metre veya zorlayarak 13 metre" duvardan duvara mı, yürüme bölümü mü? Koridorun sonu duvar mı, açık mı?
2. Çalışma "dar koridorda yol isteme" olarak mı adlandırılacak, yoksa en az 2,00 m genişliğinde bir yer aranacak mı?
3. Kişi yol vermediğinde robotun acil frenle durması kabul edilebilir mi, yoksa A2 (yumuşak takip) yazılsın mı?
4. Dikkat yükü: rakam kodu kalsın mı, yoksa hiç ikincil görev olmasın mı? (Resim sorusu önerilmez.)
5. 6,6–30 s'lik, yürüme hızına bağlı uyarı süresi danışmanla konuşuldu mu?
6. 0,80 m/s robotta alt hız sınırı 0,40 m/s (açıklık kapısı) kabul ediliyor mu?

## Dosyalar

| Dosya | İçerik |
|---|---|
| `K1_ORTAM.md` | K1'in yerleşimi, override'lar, zaman çizelgesi, verim, talimat ve alıştırma |
| `DUZELTME_NOTU.md` | denetimin 12 maddesi için ne değişti |
| `ek_hesaplar.py` → `raw/ek_hesaplar.md`, `raw/ek_walks.csv`, `raw/ek_summary.csv` | bu sürümün ek hesapları (açıklık, mesaja göre robot konumu, geç kayma, uyarı süresi, koridor eni, koridor sonu, K3 sayımı, 8 m sütunu, doğrulayıcı) |
| `hiz_kapisi.py` → `raw/hiz_kapisi.md` | hız kapısı ve beklenen verim |
| `ozet.py` → `synthetic/ozet.json`, `synthetic/ozet.md` | SENTETİK oturum özeti, iki B1 tanımıyla |
| `sekil_yerlesim_v2.py` → `fig_yerlesim_v2.png` | düzeltilmiş yerleşim (eski `fig_yerlesim.png` geçersiz) |
| `ctrl_walk.py`, `scan.py` → `raw/scan_summary.md`, `raw/scanL_summary.md` | denetleyici mantığıyla tek yürüyüş ve aday taraması |
| `kinematik_model.py`, `k3_duran_kisi.py`, `check_layout.py` → `raw/` | A1, A2, K5; duran kişi; doğrulayıcı |
| `run_synthetic.sh`, `synthetic/`; `gazebo/` | beş SENTETİK oturum; 10 m dünya ve iki kısa koşu |
| `run_all.sh`, `run_duzeltme.sh` | ilk sürümün çıktıları; bu sürümün ek çıktıları |

Ne koşturuldu: K1, geç kayma, B, E2 ve K3 denetleyici mantığıyla (5–13 m); K1 offline oturum ve Gazebo (yalnızca 10 m, ilk sürümde). Yalnızca kinematik modelle: A1, A2, K5. Yalnızca akıl yürütme: Bölüm 7'deki karıştırıcılar ve önlemleri, oturum süresi, kamera kapsaması. Türkçe ses süreleri varsayımdır; kayıt yok.

`fig_verim_bolum.png` ve `fig_zaman_cizelgesi.png` ilk sürümdendir; 8 m sütununu ve yeni `stop_x` değerini içermez.
