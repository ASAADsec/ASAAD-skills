---
name: glass-motion-tight-uz
description: O'zbek tilidagi talking-head reelni iOS glass uslubida tahrirlaydi (Uzbek-language reels). Avval jimliklarni kesadi, o'zbekcha nutqni so'z darajasida transkripsiya qiladi, keyin prujinali iOS UI, layout morphlar va o'zbekcha subtitrlarni spiker yuzini to'smasdan joylashtiradi.
---

# Glass motion, o'zbekcha (jimliklarni kesish bilan)

To'liq reel tahrirlash jarayoni, o'zbek tilida gapiriladigan videolar uchun: bo'sh pauzalarni
kesish, yuzni kuzatish, har bir gapga bitta iOS uslubidagi UI lahzasini loyihalash, uni
prujinalar (spring) bilan animatsiya qilish, o'zbekcha subtitr qo'shish, sokin UI tovushlarini
qo'shish va 1080x1920 MP4 render qilish. Grafika xuddi iOS'dan chiqqandek tuyulishi kerak:
haqiqiy iOS komponentlari, egri chiziqlar o'rniga prujinalar, kesilmasdan keyingi shaklga
aylanadigan (morph) shakllar va xiralikdan tiniqlashib keladigan matn. Apple Human Interface
Guidelines (harakat, materiallar, rang, tipografiya) asosida, vertikal reelga moslangan.

Kerakli hamma narsa shu skill ichida (skriptlar, animatsiya dvigateli, komponentlar CSS'i, UI
tovushlari va to'liq namuna), shuning uchun uni o'rnatgan har kimda bir xil ishlaydi.

**Asl skilldan farqi (o'zbekcha moslash):**

- Nutq **faster-whisper** bilan tanib olinadi (`scripts/transcribe_uz.py`, `language="uz"`).
  Parakeet faqat inglizchani tushunadi; `scripts/transcribe.py` faqat inglizcha reellar uchun
  qoldirilgan.
- Foydalanuvchi ssenariy matnini bersa, `scripts/align_script.py` so'zlarni matndan, vaqtlarni
  whisperdan oladi. O'zbekcha ASR ko'p xato qiladi, shuning uchun bu eng ishonchli yo'l.
- Kirill harflari lotinga o'giriladi; `oʻ`/`gʻ` (U+02BB) va tutuq belgisi `ʼ` (U+02BC) to'g'ri
  belgilarga keltiriladi (transkripsiyada ham, `inject.mjs` subtitrlarida ham).
- Subtitrlar so'z soni bilan birga harf soni bo'yicha ham bo'linadi (o'zbek so'zlari uzun).
- Barcha UI matnlari o'zbekcha: atamalar, raqam/sana/pul yozuvi `references/uz-ui-matnlar.md`
  da. Minglik guruhlash `counter(..., suffix, true)` bilan.
- Shriftlar lotin + kirill harflarini qamraydi, sahifa `lang="uz"`.
- Python skriptlari fayllarni UTF-8 da o'qiydi/yozadi (Windows'da ʻ/ʼ buzilmasin).

Bu hujjat matnida qulaylik uchun oddiy apostrof (o') ishlatilgan; **videoda ko'rinadigan har
qanday matnda esa ʻ va ʼ ishlatiladi.**

**Har bir ish xom klipdan jimliklarni kesishdan boshlanadi** ("Jimliklarni kesish" bo'limiga
qarang). Keyingi barcha qadamlar (yuz kuzatish, layout reja, subtitrlar, beatlar) qisqartirilgan
klip va uning qayta hisoblangan so'z vaqtlari ustida ishlaydi, hech qachon xom klip ustida emas.

**Faqat haqiqiy iOS komponentlari, o'ylab topilganlari emas.** Figma ulanishi bo'lsa, ularni
quyidagi ikki Figma manbasidan oling (tizim UI uchun iOS 16 UI Kit, kontent kartalari uchun
widget to'plami). Figma bo'lmasa yoki uning chaqiruv limiti tugasa, `assets/base.css` dagi qayta
qurilgan komponentlar va `references/ios-components.md` dagi o'lchamlardan foydalaning. Har ikki
holatda ham ularni jonli HTML sifatida qayta quring, ichiga reelning o'z so'zlari va raqamlarini
(o'zbekcha) qo'ying va prujinalar bilan animatsiya qiling.

**Xom video yuklanganda spikerning yuzi hech qachon to'silmaydi.** Avval yuzni kuzating, keyin
har bir animatsiyani yuz atrofida joylashtiring ("Xom video: yuz ochiq qolsin" bo'limi).

**Layout UI o'lchamiga qarab tanlanadi.** Katta UI animatsiyalari (widgetlar, varaqlar,
ro'yxatlar, alertlar, bitta qator yoki tugmadan kattaroq har qanday narsa) har doim oq sahifadagi
kesilgan spiker kartasida bo'ladi. To'liq ekran faqat kichik UI yoki UI'siz beatlar uchun.
Spikerni butun reel davomida bir joyda ushlab turmang, har safar to'liq ekranga ham o'tmang
("Layoutlar" bo'limi).

**Videoda hech qanday kredit yoki muallif yozuvi bo'lmaydi.** "Components: ..." qatori, suv
belgisi, ekranda manba nomlari yo'q.

## Skill ichida nima bor

| Yo'l | Vazifasi |
|---|---|
| `scripts/transcribe_uz.py` | O'zbekcha so'z darajasidagi transkript (faster-whisper, offline, CPU). Kirill -> lotin, ʻ/ʼ to'g'rilash, past ishonchli so'zlar ro'yxati |
| `scripts/align_script.py` | Foydalanuvchi bergan aniq matnni whisper vaqtlariga joylaydi |
| `scripts/transcribe.py` | Faqat inglizcha reellar uchun: sherpa-onnx + Parakeet |
| `scripts/refine_words.py` | So'z oxirlarini haqiqiy pauzalarga yopishtiradi, shunda jimliklar topiladi |
| `scripts/silence_cut.py` | Jimliklarni kesadi, `cut.mp4`, `words_cut.json`, `segments.json` yozadi |
| `scripts/check_cuts.py` | Har bir kesish nuqtasidagi ovoz darajasi (kesilib qolgan bo'g'inlarni topadi) |
| `scripts/face_track.py` | Kesilgan klipning YuNet yuz kuzatuvi -> `face.json` |
| `scripts/inject.mjs` | `beats.html` + dvigatel, yuz kuzatuvi, subtitrlardan `comp.html` yasaydi. O'zbek imlosi va harf chegarasi shu yerda |
| `scripts/check.mjs` | Har 0,1 s da yuz bilan to'qnashuv tekshiruvi + yuz qutisi chizilgan debug suratlar |
| `scripts/render.mjs` | Har bir kadrni headless Chromium bilan render qiladi (parallel sahifalar) |
| `scripts/mix_sfx.py` | UI tovushlarini ovoz ostiga `sfx_events.json` bo'yicha aralashtiradi |
| `scripts/make_sfx.py` | UI tovushlarini qayta yaratadi (`assets/sfx` da tayyor bor) |
| `assets/engine.js` | Prujinalar, yuzdan ramkalangan A/B/C/D spiker karta layoutlari, push-in, yozish, hisoblagichlar (minglik guruhlash bilan), subtitrlar, `renderAt`, `checkFace` |
| `assets/base.css` | k = 2,66 da qayta qurilgan iOS komponentlari: bildirishnoma, widget, guruhlangan qatorlar, toggle, qadamli varaq, Get tugmasi + halqa, progress bar, matn maydoni, island / live activity, qorong'i composer, pufakchalar, holat pill'i, ilova qatori, subtitrlar (uzun ibora uchun `.cap.long`) |
| `assets/template.html` | Dvigatel ishlaydigan sahifa skeleti (`lang="uz"`, lotin + kirill shriftlari) |
| `assets/sfx/*.wav` | `ui-pop`, `ui-click`, `typing-tick`, `zoom-swish`, `clean-ding` |
| `references/ios-components.md` | Komponent o'lchamlari (o'lcham, radius, shrift, rang) va har biri qaysi kit tugunidan olingani |
| `references/uz-ui-matnlar.md` | O'zbekcha iOS atamalari, imlo, raqam/sana/pul yozuvi, matn uzunligi qoidalari |
| `examples/claude-reel/` | Tayyor 30 soniyalik (inglizcha) reel: `beats.html`, `plan.json`, `phrases.txt`, `fixes.json`, `sfx_events.json`. Beat yozishdan oldin o'qing: quyidagi barcha usullar birga qanday ishlashini ko'rsatadi. Uning matnlarining o'zbekcha varianti `references/uz-ui-matnlar.md` oxirida |

## Sozlash (har ish boshida bir marta)

ffmpeg, Python 3 va Node 18+ bilan kod bajarish kerak. Ish papkasini yarating, yuklangan
videoni unga nusxalang (aslini hech qachon o'zgartirmang) va o'rnating:

```bash
RUN=~/reel-run; SK=<shu skill papkasi>; mkdir -p $RUN/models $RUN/frames && cd $RUN
cp <yuklangan video> raw.mp4
pip install faster-whisper soundfile opencv-python-headless numpy pillow   # pip so'rasa --break-system-packages qo'shing
npm init -y >/dev/null; npm i gsap@3.12.5 lucide-static@0.400.0 playwright@1.47.2 @fontsource/inter@5.0.18
# yuz modeli
curl -sSL -o models/yunet.onnx https://media.githubusercontent.com/media/opencv/opencv_zoo/main/models/face_detection_yunet/face_detection_yunet_2023mar.onnx
```

Nutq modeli birinchi ishga tushirishda Hugging Face'dan avtomatik yuklanadi va keshda qoladi
(keyin offline ishlaydi):

| Model | Hajmi | O'zbekcha sifati | Qachon |
|---|---|---|---|
| `large-v3` (standart) | ~3 GB | eng yaxshisi | doim, agar yuklab bo'lsa |
| `medium` | ~1,5 GB | o'rtacha, xatolar ko'p | tarmoq/disk cheklangan bo'lsa; ssenariy matni bilan birga |
| CT2 papka yo'li | — | — | o'zbekchaga fine-tune qilingan whisper modeli `ct2-transformers-converter` bilan CTranslate2 ga o'girilgan bo'lsa |

`large-v3-turbo` ni o'zbekcha uchun ishlatmang: kam resursli tillarda u sezilarli yomonroq.

**Windows:** buyruqlar PowerShell'da ishlaydi, bash sintaksisini moslang (`$env:SK = "..."`,
`New-Item -ItemType Directory -Force`). Ish boshida `$env:PYTHONUTF8 = "1"` qo'ying, shunda
Python ʻ/ʼ belgilarini buzmaydi. `curl` o'rniga `curl.exe` yozing. Ish papkasini qisqa yo'lda
oching (masalan `$env:TEMP\reel`): juda uzun yo'lda (260+ belgi) Python va ffmpeg "The
directory name is invalid" bilan ishga tushmaydi. Playwright'ning chromium'i buzilgan bo'lsa
(`spawn UNKNOWN`, "side-by-side configuration"), `browser.mjs` o'zi
`%LOCALAPPDATA%\ms-playwright\chromium_headless_shell-*` ni topadi; topmasa `CHROME_PATH`
ni o'sha `chrome-headless-shell.exe` ga qo'ying. `silence_cut.py` ffmpeg 7+ (`-/filter_complex`)
va eski versiyalar bilan ishlaydi; ffmpeg 9 da `-vsync` ham yo'q, o'rniga `-fps_mode`.

Chromium: Playwright'da brauzer bo'lmasa `npx playwright install chromium` ni ishga tushiring
(oldindan o'rnatilgan bo'lsa o'tkazib yuboring; aniq bir faylni ishlatish uchun `CHROME_PATH`
ni o'rnating). Har bir `node` skriptini ish papkasidan ishga tushiring, shunda u `node_modules`
ni topadi.

## Jimliklarni kesish (doim yoqilgan, 0-qadam)

Maqsad: bo'sh havo yo'q, uzun pauzalar yo'q, lekin nutq tabiiy eshitiladi (kesilgan undoshlar
yo'q, pulemyotdek jump cut yo'q).

**Standart qiymatlar (foydalanuvchi so'rasa o'zgartiring):**

| Sozlama | Standart | Ma'nosi |
|---|---|---|
| `max_gap` | 0,35 s | So'zlar orasidagi bundan uzun har qanday pauza kesiladi |
| `pad` | 0,12 s | Har bir segmentning birinchi so'zidan oldin va oxirgi so'zidan keyin qoldiriladigan ovoz |
| Natijaviy pauza | ~0,15-0,25 s | Kesishdan keyin iboralar orasidagi nafas |
| Boshi / oxiri | 0,10 s / 0,30 s | Reelning eng boshida / oxirida qoldiriladigan jimlik |
| Har kesishdagi audio fade | 10 ms kirish + 10 ms chiqish | Chiqillashning oldini oladi |

Presetlar: "tight / jump-cut" -> max_gap 0,20, pad 0,06. "natural / pauzalar qolsin" ->
max_gap 0,60, pad 0,18.

O'zbekcha nutqda qo'shimchalar so'z oxirida (-lar, -ni, -ga, -dan, -mi) va ko'pincha
pasayib, sekin aytiladi. Agar kesishdan keyin so'z oxirlari "yutilgan"dek eshitilsa, avval
`pad` ni 0,15 ga ko'taring.

**Usul:**

```bash
ffmpeg -v error -y -i raw.mp4 -ac 1 -ar 16000 raw16k.wav
ffmpeg -i raw.mp4 -af silencedetect=noise=-32dB:d=0.3 -f null - 2>&1 | grep silence_ > silences.txt
python3 $SK/scripts/transcribe_uz.py raw16k.wav words.json large-v3
# ixtiyoriy, lekin tavsiya etiladi: foydalanuvchi ssenariy matnini bergan bo'lsa
python3 $SK/scripts/align_script.py words.json script.txt words_aligned.json   # keyin words.json o'rniga words_aligned.json
python3 $SK/scripts/refine_words.py words.json silences.txt raw16k.wav words_refined.json
python3 $SK/scripts/silence_cut.py raw.mp4 words_refined.json cut.mp4 words_cut.json 0.35 0.12
python3 $SK/scripts/check_cuts.py raw16k.wav segments.json
```

`transcribe_uz.py` argumentlari: `<wav> <chiqish.json> [model=large-v3] [til=uz] [prompt]`.
**Prompt qoidasi (haqiqiy videoda sinalgan):**

- **Ssenariy bo'lsa, uning birinchi gapini prompt qiling.** Haqiqiy o'zbekcha reelda `medium`
  promptsiz butun 20 soniyadan faqat "watch the video" ni chiqardi; ssenariyning birinchi gapi
  prompt qilinganda hamma gaplarni to'g'ri joyda tanidi. Bu holda birinchi segment
  `PROMPT TAKRORLANDI` deb belgilanadi, lekin u haqiqatan aytilgan bo'lsa, normal.
- **Ssenariy bo'lmasa,** avval promptsiz ishga tushiring. Natija bo'sh, boshqa tilda yoki
  ma'nosiz bo'lsa, brend/ism ro'yxati bilan qayta urinib ko'ring (`"Claude, Figma, Telegram."`).
  Shunda ham bo'sh chiqsa, foydalanuvchidan matnni so'rang. Umumiy gaplarni prompt qilmang:
  whisper ishonchsiz joylarda ularni so'zma-so'z "eshitib" qo'yadi.

`python3 $SK/scripts/transcribe_uz.py raw16k.wav words.json large-v3 uz "<ssenariyning birinchi gapi>"`.
Inglizcha yoki ruscha reel uchun til `en` / `ru`.

**Ssenariysiz ish (haqiqiy videoda sinalgan):** `large-v3` promptsiz ham o'zbekcha nutqni
gap darajasida to'g'ri bo'ladi, lekin so'zlarni fonetik yozadi (`allaxichon`, `tuturarsiz`).
Transkriptdan aytilgan gaplarni to'g'ri imloda o'zingiz tiklang va `script.txt` ga yozib
`align_script.py` bilan joylang. Noaniq bo'laklarni (5-6 s) qayta taniting: oldingi gapni
prompt qiling, `beam_size=8` bering va `language='tr'` bilan ham solishtiring (turkcha model
o'zbekcha so'z o'zaklarini ko'pincha aniqroq eshitadi). Faqat o'sha bo'lakning o'zidagi
gapni prompt qilmang, u qaytarib yoziladi. Python yordamchi faylini `re.py`, `json.py` kabi
standart modul nomi bilan atamang. Tiklangan, lekin ishonchsiz so'zlarni foydalanuvchiga
alohida ayting.

**Disk joyi:** `large-v3` ~3 GB bo'sh joy talab qiladi. Joy yetmasa (`not enough space on
the disk`), `medium` + ssenariy matni bilan ishlang: so'zlar matndan olinadi, modeldan faqat
vaqtlar kerak, buning uchun `medium` yetarli.

**Ssenariy aytilganga mos bo'lsin.** Foydalanuvchi bergan matn ko'pincha taxminiy bo'ladi
(sinovda matnda "2:" deb yozilgan, ovozda esa "ikkinchi qadam" deyilgan; matnda "bir skill",
ovozda "bittagina skill"). `align_script.py` chiqargan "almashtirilgan" bo'laklarni o'qing va
`script.txt` ni aytilgan so'zlarga moslang, imlo xatolarini tuzating (`qiliob` -> `qilib`),
keyin qayta moslang. Subtitrda faqat aytilgan so'zlar bo'ladi.

**Video allaqachon kesilgan bo'lsa** (foydalanuvchi aytsa yoki silencedetect deyarli hech narsa
topmasa): `silence_cut.py` ni `max_gap` 5 bilan ishga tushiring. U hech narsa kesmaydi, lekin
keyingi qadamlar uchun `cut.mp4`, `words_cut.json` va `segments.json` ni yozadi.

1. **Ssenariy matnini so'rang.** O'zbekcha ASR (ayniqsa `medium`) so'zlarni, qo'shimchalarni
   va brend nomlarini adashtiradi. Foydalanuvchida gapirilgan matn bo'lsa, `script.txt` ga
   saqlang va `align_script.py` ni ishlating: u almashtirilgan, qo'shilgan va olib tashlangan
   so'zlarni chop etadi. Ssenariy so'zma-so'z aytilmagan bo'lsa, ko'p "almashtirilgan"
   bo'laklar chiqadi: ularni ko'rib chiqing, matnni haqiqiy aytilganiga moslang.
2. Transkript chiqishini o'qing. `transcribe_uz.py` past ishonchli (p<0,5) so'zlarni alohida
   ko'rsatadi. Ism yoki brend noto'g'ri eshitilganga o'xshasa, taxmin qilmang: uni subtitr va
   UI'ga qo'ymang yoki foydalanuvchidan imlosini so'rang. Noto'g'ri tanilgan so'zlarni
   `fixes.json` ga yozing (`{"Klod": "Claude", "sun iy": "sunʼiy", "telefonga,": "telefonga,"}`;
   kalit bitta so'z yoki ikki so'zli juftlik bo'lishi mumkin).
3. Ruscha/inglizcha aralash so'zlar (kod-switching) o'zbekcha nutqda odatiy: whisper ularni
   kirillda yozsa, skript lotinga o'giradi ("компьютер" -> "kompyuter"). Brend nomlarini asl
   yozilishida qaytaring: `fixes.json` kaliti o'girilgandan keyingi lotin shakli bo'ladi
   ("Айфон" -> "Ayfon", shuning uchun `{"Ayfon": "iPhone"}`). Kalitlarda `o'` yoki `oʻ`
   farqi yo'q.
4. `refine_words.py` muhim: nutq modeli har so'z oxirini keyingi pauzaga cho'zib yuboradi,
   usiz har bir oraliq 0 s ko'rinadi va hech narsa kesilmaydi.
5. Transkript nutqning biror qismini o'tkazib yuborsa (g'o'ldirash, kulgi), detektor topgan
   jim bo'lmagan ovozni saqlang; transkript belgilamagan ovozni hech qachon kesmang. whisper
   `vad_filter` yoqilgan, u juda past ovozli so'zlarni tashlab ketishi mumkin: shuning uchun
   ham silencedetect bilan solishtiring.
6. Noto'g'ri boshlangan va takrorlangan gaplarni faqat aniq bo'lsa olib tashlang (bir xil
   ibora 3 s ichida qayta boshlangan); aks holda so'zlarga tegmang, faqat jimlikni kesing.
7. `check_cuts.py` har bir birikmadagi darajani chop etadi; taxminan -45 dB dan yuqori
   bo'lsa, bo'g'in yoki nafas kesilgan bo'lishi mumkin: `pad` ni oshirib, qayta kesing.
8. Foydalanuvchiga oldin/keyin davomiylikni ayting (`silence_cut.py` chop etadi).

300 dan ko'p segment bo'lsa, bo'laklab kesing va concat demuxer bilan birlashtiring.
Platforma uzunlik chegarasini talab qilsa, jimlik kesilgandan keyin qancha oshganini ayting;
so'ralmasa ovozni tezlashtirmang.

## Beshta qoida (HIG'dan, videoga qo'llangan)

1. **Maqsadli.** Harakat nimanidir tushuntiradi: narsa qayerdan keldi, nimaga aylandi, nima
   bo'ldi. Bezak uchun harakat yo'q, doimiy yaltirash, aylanish yoki tebranish yo'q. Sekin
   davomiy tebranishdan (taxminan 0,2 Hz) butunlay qoching.
2. **Qisqa va aniq.** Javob harakatlari 0,25-0,5 s va aynan so'zga tushadi. Tomoshabin
   animatsiya tugashini hech qachon kutmasligi kerak.
3. **Fizik.** Hamma narsa prujinada harakatlanadi, inersiyani saqlaydi va qanday kirgan
   bo'lsa, shunday chiqadi. Yuqoriga sirpanib kirgan narsa pastga chiqadi, hech qachon yon
   tomonga emas.
4. **Uzluksiz.** Yangi obyektga kesishdan ko'ra bitta obyektning o'zgarishini afzal ko'ring
   (bildirishnoma -> widget -> pill). Ko'z bog'liq beatlar orqali bitta narsani kuzatadi.
   Layout o'zgarishlari ham spiker kartasining morphi, hech qachon keskin kesish emas.
5. **To'xtatib bo'ladigan.** Yangi beat joriy obyektni qayerda bo'lsa, o'sha yerdan qayta
   yo'naltiradi; hech qachon chiqish va kirishni orasida bo'sh vaqt bilan navbatga qo'ymang.

Jimlik kesishlari videoda jump cut hosil qiladi; jump cut paytida harakatda bo'lgan UI
element silliq harakatlanishda davom etadi (grafika vaqt chizig'i uzluksiz, faqat video
sakraydi). Jump cut ko'zga qo'pol tashlansa, uni layout morph, yumshoq push-in o'zgarishi
yoki aynan shu kadrga tushadigan UI kirishi bilan yashiring.

## Qat'iy uslub, erkin tasavvur

Uslubni saqlang: toza oq sahifa, haqiqiy kit komponentlari, prujinalar, tizim ranglari, SF
uslubidagi shrift, bitta beatga bitta g'oya, yuz doim ochiq. Qolgan hamma narsa, jumladan
spiker qayerda turishi ham, hikoya uchun loyihalanadi. Har reelda bitta skrinshotga arziydigan
morphga intiling (javobni ushlagan widgetga aylanadigan bildirishnoma, kalit so'zda to'liq
ekranga ochiladigan spiker kartasi).

Ilovalar, texnologiya, sun'iy intellekt, mahsulotlar va ish jarayonlari haqidagi talking-head
videolarga mos. To'y/kinematografik montaj yoki video ustidagi komediya uchun emas.

## Sahifa: toza oq, harakat baribir ko'rinadi

- **Sahifa `#FFFFFF`, doim.** UI ortida gradient, fon rasmi, tekstura yoki rangli fon yo'q.
  To'liq ekranli beatlarda video sahifani qoplaydi; u kichrayib qaytganda sahifa yana oq.
- **Videosiz** oq sahifa butun kadr; kompozitsiyani vertikal markazlang, pastki yarmi bo'sh
  qolmasin.
- **Rang o'rnini chuqurlik bosadi.** Oq fonda harakat faqat shakl, masshtab va soya orqali
  o'qiladi. Har bir harakatlanuvchi elementda soya bor va soya u bilan birga harakatlanadi:
  ko'tarilgan narsada soya kattaroq va yumshoqroq; bosilganda soya qisqaradi.
- **Xiralashtirish kulrang, oq emas.** Alertlar va varaqlar `rgba(0,0,0,.20)` bilan
  xiralashtiradi (iOS xatti-harakati), lekin parda faqat oq sahifani qoplaydi, hech qachon
  spikerning yuzini emas.
- Oq fonda kitning yorug' variantlari; video ustida qorong'i variantlari (to'liq ekran
  layout). Oq sahifadagi qorong'i widget yaxshi kontrast beat.

## Layoutlar (video bilan)

Kesilgan karta layoutlari (A, C, D) reelning asosi; to'liq ekran (B) urg'u. Har bir beat uchun
**UI qanchalik kattaligiga** qarab tanlang, keyin xilma-xillik qo'shing.

| Layout | Spiker | UI joyi | Nima uchun |
|---|---|---|---|
| **A. Pastki karta** (standart) | Yumaloq karta x 48-1032, y 880-1872, radius 66 | Yuqoridagi oq zona (y 120-~750), subtitr y ~758 da; kartaning yuqori chetiga chiqishi mumkin | **Katta UI:** widgetlar, morph bo'ladigan bildirishnomalar, pickerlar, alertlar, xabarlar |
| **C. Yuqori karta** | Yumaloq karta x 48-1032, y 120-1112 | Subtitr y ~1138 da, pastdagi oq zona (y ~1240-1840) | **Katta UI**, uzoq A seriyasidan keyin xilma-xillik uchun, yoki yuz kadrda baland joylashganda |
| **D. Spiker pufakchasi** | Yuqori burchakda kichik yumaloq karta (~360x480, radius 48), yuz to'liq ichida | Deyarli butun oq sahifa | **Juda katta UI:** uzun ro'yxatlar, ko'p qatorli varaqlar, yonma-yon solishtirish |
| **B. To'liq ekran** | Video 1080x1920 ni to'ldiradi, radius 0, oq sahifa yo'q | Iyakdan pastda ko'krak/tizza qismida kichik panel, yoki bosh tepasida joy bo'lsa o'sha yerda | **Kichik UI yoki UI'siz:** bitta qator, havola paneli, bitta tugma, toggle, pill, 1-3 qatorli panel; shaxsiy yoki hissiy gaplar; faqat subtitrli re-hook |

**Har bir beat uchun layoutni qanday tanlash**

1. Beatga kerak bo'lgan UI'ni eng katta lahzasida o'lchang (beat davomida keyinroq
   qo'shiladigan qatorlar bilan). O'zbekcha matn inglizchadan uzunroq: o'lchashni haqiqiy
   o'zbekcha matn bilan qiling.
2. **UI ~420px dan baland yoki bitta qatordan keng** (widgetlar, varaqlar, ro'yxatlar,
   alertlar, ko'p bosqichli morphlar) -> karta layout: standart A, xilma-xillik uchun C, juda
   katta yoki uzun ro'yxatlar uchun D. **Hech qachon to'liq ekran emas.**
3. **Ko'krak zonasiga sig'adigan UI (<= ~420px baland, bitta oddiy element) yoki UI yo'q**
   -> B mumkin. Uni nimadir qo'shadigan joyda ishlating (shaxsiy gap, hook, ochilish), har
   kichik beatda emas.
4. B tanlangan, lekin ko'krak zonasi (yuz xavfsiz qutisidan 60px pastdan y 1640 gacha) UI
   balandligidan kichik bo'lsa, karta layoutni ishlating.

**Xilma-xillik qoidalari (o'lcham layout oilasini tanlagandan keyin)**

- Har qanday reelda **kamida 2 ta layout**, 30 s dan uzun reelda **kamida 3 ta**, kontent
  imkon bersa (butunlay katta UI'dan iborat reel A, C va D ni almashtirishi mumkin).
- Keyingi beat boshqa karta layoutni ham ishlata olsa, bitta karta holatini ~15 soniyadan
  ko'p ushlab turmang; A va C ni almashtiring yoki ro'yxat uchun D ga o'ting.
- **To'liq ekran (B) urg'u, taxminan vaqtning 15-35%**, qisqa bo'laklarda (2-8 s). Beatda
  katta UI bo'lsa, shunchaki o'zgartirish uchun to'liq ekranga o'tmang.
- Layoutni gap yoki g'oya chegarasida almashtiring, hech qachon ibora o'rtasida emas, va har
  ~4 soniyadan tez-tez emas.
- Hook birinchi UI'si talab qilgan layoutda ochiladi: kichik element yoki faqat spiker
  bo'lsa B, katta widget yoki bildirishnoma morphi bo'lsa A yoki C.

**Layout o'tishlari (doim morph, 0,55 s MORPH)**

- Spiker kartasining left/top/width/height/radius qiymatlari birga keyingi layout
  to'rtburchagiga o'tadi; ichidagi video `object-fit: cover` bo'lib qoladi va uning ramkasi
  (object position) u bilan birga o'zgaradi, shunda yuz har lahzada kadrda qoladi.
- Eski layoutdagi UI morph boshlanishidan 0,15 s oldin chiqadi (yoki bir xil obyekt bo'lsa,
  yangi joyiga qayta yo'naltiriladi); yangi layout UI'si morph o'rnashgandan 0,08 s keyin
  kiradi.
- A -> B va C -> B: karta to'liq kadrgacha o'sadi, radius 66 -> 0, karta soyasi so'nadi.
  B -> A / C / D: video kartasiga qaytib kichrayadi, oq sahifa yana ko'rinadi.
  A <-> C: karta boshqa yarmiga sirpanadi, oq zona tomonini almashtiradi.
- Layoutlar orasida hech qachon kesmang.

**Video ustidagi UI (layout B)**

- Qorong'i materiallardan foydalaning: `rgba(28,28,30,.55)` to'ldirish, `backdrop-filter:
  blur(30px) saturate(160%)`, 1px chegara `rgba(255,255,255,.14)`, ichki yorug'lik
  `inset 0 1px 0 rgba(255,255,255,.12)`, oq matn, `#0A84FF` / `#30D158` / `#FF9F0A` urg'ulari
  (kitning qorong'i variantlari). Yorug' fon ustida panel ortiga 35% qora xiralashtirish
  qatlamini qo'shing (HIG shaffof shisha qoidasi).
- ~y 1100 dan pastga yumshoq `linear-gradient(transparent, rgba(0,0,0,.45))` panellar va
  subtitrlarni o'qishga yordam beradi; u iyakdan pastda to'xtashi kerak.
- Panellar ko'krak zonasida turadi: yuz xavfsiz qutisi pastidan 60px dan y 1640 gacha
  (platformaning pastki UI'sidan uzoqroq). Sig'masa, beat karta layoutga o'tadi.
- B dagi subtitrlar ham shu ko'krak zonasida, yumshoq soyali oq matn.

## Xom video: yuz ochiq qolsin

### 1. Hech narsa loyihalashdan oldin yuzni kuzating

```bash
python3 $SK/scripts/face_track.py cut.mp4 face.json models/yunet.onnx 0.1
ffmpeg -v error -y -i cut.mp4 -vf scale=1080:1920 -q:v 2 -start_number 0 frames/%05d.jpg
```

Uni xom klipda emas, jimligi kesilgan klipda ishga tushiring (manba 1080x1920 bo'lmasa,
kesilgan klipning 1080x1920 proksisini kuzating). YuNet bir marta yuklangandan keyin offline
ishlaydi; MediaPipe'ning modellari yo'q bo'lishi mumkin. U saqlaydigan xavfsiz quti: yuz +
tepadagi soch + pastdagi iyak va bo'yin + quloqlar. Biror qismda yuz topilmasa (boshqa
tomonga qaragan, B-roll), oxirgi qutini ushlab turing. Detektor xatolari (bir-ikki namunada
medianadan uzoqqa sakragan quti, ko'pincha qo'l) oldingi yaxshi quti bilan almashtiriladi.
Umuman yuz topilmasa, kadrlarga o'zingiz qarang va bosh qutisini qo'lda belgilang. Jimlik
kesishdagi jump cutlar boshni to'satdan siljitishi mumkin; har bir kesish nuqtasidan keyin
yuz qutisini tekshiring.

Dvigatel har bir karta layoutni median xavfsiz qutidan avtomatik ramkalaydi: yuz pufakchada
(D) markazda, katta kartalarda (A, C) xavfsiz quti 20-50px ichkarida, B subtitr joyi esa
klipdagi eng pastki yuz qutisidan 72px pastdan boshlanadi.

### 2. Yuz atrofida joylashtiring

- Har bir karta layoutni (A, C, D) butun xavfsiz quti karta ichida, ideal holda har bir
  chetdan 40px ichkarida bo'ladigan qilib ramkalang (dvigatel buni median yuz qutisidan
  qiladi; yuz g'ayrioddiy katta bo'lsagina `options.json` da karta to'rtburchaklarini
  `{"CARD": {"A": {...}}}` ko'rinishida almashtiring).
- **UI karta chetiga chiqishi mumkin** (yarmi oqda, yarmi videoda turgan widget juda chiroyli
  ko'rinadi), lekin hech qachon yuz xavfsiz qutisiga 40px dan yaqin emas.
- **Subtitrlar** ham shu qoidaga bo'ysunadi: kartaning yonida oq fonda, yoki B da iyakdan
  pastdagi ko'krak qismida. Hech qachon ko'z yoki og'iz ustidan emas.
- **Pardalar, sahifa xiraligi va shisha** hech qachon yuz ustida turmaydi.
- Push-inlar (masshtab 1 -> 1,06) yuzni kadr ichida va UI'dan uzoqda saqlaydi; zoomdan keyin
  qayta tekshiring, chunki yuz kattalashadi.

### 3. Renderdan oldin tekshiring (majburiy)

`engine.js` yuz qutisini video elementining ekrandagi haqiqiy to'rtburchagidan kanvas
koordinatalariga o'tkazadi (shunday qilib u har bir layout, morph va zoomda to'g'ri qoladi)
va `data-ui` bilan belgilangan har bir ko'rinadigan elementni unga qarshi tekshiradi. Uni har
0,1 s da ishga tushiring:

```bash
node $SK/scripts/check.mjs . 0.5,2.4,4.7,8.6,12,16.5,20,23.3,27   # vaqtlar = beatlar, morphlar, jump cutlar
```

Har qanday to'qnashuv xato: elementni siljiting, kichraytiring yoki vaqtini o'zgartiring va
qayta tekshiring. Render faqat `checkFace: all clear` chop etilganda boshlanadi. Har bir
animatsiyali UI elementi va subtitrni `data-ui` bilan belgilang (konteyner bolalarini kesib
qo'ysa, tekshiriladigan to'rtburchakni ham shunday kesing). Keyin `debug/` dagi suratlarni
oching (yuz qutisi qizil chizilgan) va har birini ko'ring: har bir beat va har bir layout
o'tishi uchun bittadan, plyus morph o'rtasida bitta.

## Ko'rinish (boshlang'ich qiymatlar)

| Element | Sozlama |
|---|---|
| Kanvas | 1080x1920, 30fps. Oq sahifa `#FFFFFF`. Yon chekka 48px. B da hamma narsani y 1660 dan yuqorida saqlang (platforma UI) |
| Masshtab | Kit komponentlari iOS nuqtalarida (390pt ekran). Har bir o'lcham, radius, padding va shriftni **k = 2,66** ga ko'paytiring (370pt bildirishnoma = 984px keng). To'liq kenglikdagi panellar 2,77. Widget to'plami kartalari: 720px kartani 640-900px ga masshtablang (UI zonasi qisqa bo'lsa kichikroq) |
| Spiker kartasi | Radius 66 (pufakcha uchun 48), soya `0 2px 6px rgba(0,0,0,.06), 0 24px 60px rgba(0,0,0,.14)`; video `object-fit: cover`, yuz kuzatuvidan ramkalangan |
| Yorug' material (oq ustida shisha) | to'ldirish `rgba(242,242,247,.86)`, `backdrop-filter: blur(30px) saturate(180%)`, 1px chegara `rgba(0,0,0,.06)`, soya `0 2px 6px rgba(0,0,0,.05), 0 18px 50px rgba(0,0,0,.10)`. Spiker kartasi ustida (yuzdan uzoqda) videoni haqiqiy shishadek xiralashtiradi. Ekranda maksimal 2 ta |
| Qorong'i material (video ustida shisha) | yuqoridagi "Video ustidagi UI" ga qarang |
| Kartalar | Oq ustidagi oq `#FFF` ga soya `0 1px 2px rgba(0,0,0,.04), 0 12px 40px rgba(0,0,0,.08)` va 1px `rgba(0,0,0,.05)` chegara kerak; guruhlangan qatorlar o'rniga `#F2F2F7` to'ldirish |
| Shakllar | Pill va tugmalar uchun kapsula. Kit radiuslari x k (bildirishnoma 23pt -> 61px, alert 14pt -> 37px, guruhlangan qator 10pt -> 27px). Widgetlar o'z radiusini masshtablangan holda saqlaydi. Konsentrik burchaklar: ichki = tashqi - padding |
| Shrift | Kit SF Pro / SF Pro Text ishlatadi. O'rnatilgan bo'lsa SF Pro (Apple litsenziyasi Apple platformasi UI maketlarini qamraydi, bular shunday), aks holda **Inter** `font-feature-settings:'ss01','cv11'` bilan. Kitning o'lchamlari x k va tracking'ini saqlang (Body 17/22pt -0,408, Footnote 13/18pt -0,078). Erkin sarlavhalar: katta sarlavha 102px bold, sarlavha 84px; asosiy raqamlar 220-280px, `font-variant-numeric: tabular-nums`. ʻ va ʼ Inter'ning lotin to'plamida bor; kirill uchun template kirill fayllarini yuklaydi |
| Ranglar (yorug', oq ustida) | label `#000`, ikkilamchi `rgba(60,60,67,.6)`, ajratgich `rgba(60,60,67,.36)`, guruh foni `#F2F2F7`, ko'k `#007AFF`, yashil `#34C759`, qizil `#FF3B30`, to'q sariq `#FF9500`, binafsha `#AF52DE`, toggle o'chiq yo'li `#E9E9EA` |
| Ranglar (qorong'i, video ustida yoki qorong'i kartalarda) | label `#FFF`, ikkilamchi `rgba(235,235,245,.6)`, karta `#1C1C1E`, ko'k `#0A84FF`, yashil `#30D158`, qizil `#FF453A`, to'q sariq `#FF9F0A`, binafsha `#BF5AF2`, toggle o'chiq yo'li `rgba(120,120,128,.32)` |
| Urg'u rangi | Har reelga bitta urg'u (tizim ko'ki, yoki tanlangan widgetning o'z palitrasi). Yashil/qizil/to'q sariq faqat muvaffaqiyat, xato, ogohlantirish ma'nosida |
| Ikonkalar | Lucide, 2px chiziq, yumaloq uchlar, SF Symbols o'rnida. Hech qachon Apple logotipi, haqiqiy Apple ilova ikonkalari (Messages, AirDrop, Photos...), Face ID belgisi yoki Apple mahsulot tasvirlari emas |

## O'zbekcha matn: subtitr va UI

- **UI matnlari o'zbekcha**, lotin yozuvida, ʻ (U+02BB) va ʼ (U+02BC) bilan. Atamalar,
  raqam, sana, vaqt va pul yozuvi uchun `references/uz-ui-matnlar.md` ni oching. Komponentning
  inglizcha namuna matnini ("Notification Title", "Cancel", "Done") hech qachon qoldirmang.
- **Raqamlar:** minglik guruhlar ingichka bo'shliq bilan (`12 500`), kasr vergul bilan
  (`2,3 s`), vaqt 24 soatlik (`14:30`), pul `12 500 soʻm`. Hisoblagich minglik guruhlasin
  desangiz: `counter(el, 0, 12500, t, 1.0, 'power2.out', ' soʻm', true)`. Yillarni
  guruhlamang.
- **Uzunlik:** o'zbekcha matn 20-40% uzunroq. Tugma, pill va qatorlarning sig'ishini
  snapshotlarda tekshiring. Sig'masa qisqaroq so'z tanlang yoki kartani balandroq qiling;
  matnni `…` bilan kesmang va shriftni kitdan kichraytirmang.
- **Subtitrlar** `words_cut.json` dan avtomatik yasaladi: tinish belgisida, 0,3 s pauzada,
  4 so'zda yoki ~24 harfda (qaysi biri oldin) bo'linadi. 24 harfdan uzun iboralar avtomatik
  54px ga tushadi; `inject.mjs` 28 harfdan uzunlari haqida ogohlantiradi, ularni
  `phrases.txt` da bo'ling. Harf chegarasini `options.json` da `{"CAP_CHARS": 22}` bilan
  o'zgartiring.
- **`phrases.txt`** gaplarni ma'no bo'yicha bo'lishning eng yaxshi yo'li. O'zbekchada
  so'z tartibi SOV (fe'l oxirida), shuning uchun iborani fe'ldan oldin uzmang: "Claude
  videongizni / toʻliq tahrirlaydi." yaxshi, "Claude / videongizni toʻliq tahrirlaydi."
  ham bo'ladi, lekin "Claude videongizni toʻliq / tahrirlaydi." yomon. Aniqlovchini
  aniqlanmishdan ajratmang ("har bir / jimlik" emas, "har bir jimlik").
- **Layout o'zgarishidan keyingi birinchi ibora** kechikib chiqadi: karta morphidan 0,38 s,
  to'liq ekrandan (B) kartaga o'tishda 0,75 s keyin (yuz subtitr joyidan uzoqroq o'tadi). Agar
  `inject.mjs` chiqishida biror ibora 0,5 s dan kam ko'rinsa, uni keyingi ibora bilan
  birlashtiring yoki layout o'zgarishini boshqa gap chegarasiga suring. B dan chiqish
  qisqa iboralarni yeydi, shuning uchun B ni uzun gap bilan boshlanadigan joyga qo'ying.
- **Spiker kameraga yaqinlashsa** (yuz qutisi kartaning yuqori chetidan chiqadi) va subtitr
  yuzga tegsa: `options.json` da kartani pastroq qiling va subtitrni ko'taring, masalan
  `{"CARD":{"A":{"x":48,"y":930,"w":984,"h":942,"r":66}},"CAPTION":{"A":736}}`. Qancha
  kerakligini `showFace(t)` va `.cap` to'rtburchaklarini solishtirib o'lchang.
- `phrases.txt` dagi so'zlar transkriptdagi so'zlarga aynan mos bo'lishi kerak (katta-kichik
  harf, apostrof turi va tinish belgilari e'tiborga olinmaydi). `o'` deb yozsangiz ham
  subtitrda `oʻ` bo'lib chiqadi.
- **UI kirishi so'zga tushadi:** o'zbekchada fe'l gap oxirida keladi, shuning uchun "harakat
  fe'lda" qoidasi ko'pincha beatning oxiriga to'g'ri keladi. Ot (narsa) kelganda UI kiradi,
  fe'l (yuborildi, yoqildi, tayyor) kelganda harakat qiladi.

## 1-manba: iOS 16 UI Kit (tizim komponentlari)

`https://www.figma.com/design/sTP0jjGBLQeZuiF3mqhIHX/iOS-16-UI-Kit-for-Figma--Community-?node-id=5-54`
fileKey `sTP0jjGBLQeZuiF3mqhIHX`, sahifa `Components` = `5:54`. Har bir bo'limda variantli
komponent to'plamlari bor (`Dark Mode=False/True`, `Type=...`). Ma'lum bo'lgan yorug'
variantlar ko'rsatilgan; qorong'i variantlar va qolganlari uchun to'plam id'sida
`get_metadata`.

| Komponent | To'plam id | Yorug' variantlar (id) | Gap nima haqida bo'lsa... |
|---|---|---|---|
| Notification | `34:470` | Default `1259:11286`, With image `1259:10027`, Stacked 2 `122:5996`, Stacked 3 `1259:11943`, Pressed `603:5816` | xabar, eslatma, "sizga keldi", hook |
| Live Activities | `403:6569` | `403:6478` (qorong'i `1259:9967`) | davom etayotgan narsa: yetkazib berish, taymer, hisob |
| Alert | `9:1330` | 1 tugma `9:1605`, 2 gorizontal `125:48080`, 2 vertikal `10:1953`, 3 tugma `10:1964` | qaror, ogohlantirish, "ishonchingiz komilmi" |
| Center Alert | `839:6968` | (get_metadata) | katta holat: saqlandi, tayyor, nusxalandi |
| Action Sheet | `146:5248` | (get_metadata) | pastdan tanlovlar |
| Sheets | `1151:9642` anchored, `1169:9457` floating | floating `1151:9513`, anchored header `1151:9512` | chuqurroq tafsilot, sozlamalar, ro'yxat |
| Contextual Menu | `23:1271` | `23:1300` (qorong'i `1101:21200`) | element ustidagi variantlar, solishtirish |
| Toggle | `10:2367` | yoniq `10:2583`, o'chiq `10:2586` (qorong'i `10:2589` / `10:2591`) | ha/yo'q, yoqilgan, nimanidir yoqish |
| Slider | `10:5488` | `10:2596`, ikonkali `11:3880` | miqdor, daraja, ko'proq/kamroq |
| Buttons | `839:9676` | Filled `839:9700`, Tinted `839:9707`, Gray `839:9714`, Plain `839:9721` | harakatga chaqiriq, bosish |
| Segmented Picker | `7:911` | 3 variant markazda `6:833`, 2 variant `6:826`; segmentlar `6:804` / `6:808` | A va B, rejim almashtirish |
| Table Views | `1033:9656` | batafsil ro'yxat `1033:8170`, katta `1169:10223` | sozlama qatorlari, imkoniyatlar ro'yxati |
| Text Field | `211:5261` | Default `211:5737`, Typing `211:5757`, Typed `211:5762` | prompt yozish, qidiruv, havola, kiritish |
| Messages | `802:5806` | yuboruvchi `802:6616`, yuboruvchi yetkazildi `802:6586`, qabul qiluvchi `802:6919` | suhbat, javob, AI chat |
| Tab Bar / Navigation Bar | `8:1602` / `1179:11121` | (get_metadata) | to'liq ilova ekranini ramkalash |
| Pickers / Color Picker | `55:2597` / `70:5319` | (get_metadata) | sana, qiymat, rang tanlash |
| Kit widgetlari | `71:8672` | kichik `71:8795`, o'rta `71:8796`, katta `71:8797` | kichik tizim uslubidagi widgetlar |

**Kitdan ishlatmang:** Wallpaper (`5:231`), Sign in with Apple, Face ID, Share Sheet'ning
ilovalar qatori va "Apple Resources" ramkasi. Komponentlar ichidagi namuna ilova ikonkalari
Lucide belgili gradient plitkaga (urg'u rangida) aylanadi.

Figma'dan olingan komponentlarning matnlari inglizcha bo'ladi: ularni har doim
`references/uz-ui-matnlar.md` dagi o'zbekcha atamalar bilan almashtiring va o'zbekcha matn
uzunligiga moslab kenglikni tekshiring.

## 2-manba: widget to'plami (kontent kartalari)

"100 Pixel Perfect Widgets" (Figma Community)
`https://www.figma.com/design/WlezR4dZpPnyjNP6vOVUb3/100-Pixel-Perfect-Widgets--Community-?node-id=1-61`
fileKey `WlezR4dZpPnyjNP6vOVUb3`, sahifa `Widgets` = `1:61`. Har bir widget 1080x1080 ramka,
(180,180) da 720x720 karta, radius ~120. Faqat kartani qayta quring (kulrang fonni emas); oq
sahifada unga yuqoridagi karta soyasini bering. Widgetlar katta UI: ular har doim karta
layoutda (A, C yoki D), hech qachon to'liq ekranda emas. Tanlashdan oldin skrinshotni
tekshiring: nomlar chalg'itishi mumkin (94 Balance pul emas, dizayn tamoyillari kartasi).

- **Hisoblagichlar va statistika:** 53 Followers `1:4549`, 50 Milestone `1:2869`, 98 Traffic ranking `1:3405`, 97 Screen time `1:3336`, 58 Walking `1:4528`, 75 Steps indicator `1:4266`, 82 Active calories `1:3727`, 70 Calories tracker `1:4474`, 20 Heart rate `1:18754`, 22 Water balance `1:14274`, 28 Days left `1:15805`, 100 Last day `1:3772`, 47 Internet Upload `1:4557`, 51 Internet Download `1:3260`
- **Pul:** 33 Income `1:5034`, 34 Income simple `1:5008` (moviy-yashil, USD chip, katta summa, tugma; o'zbekcha reelda `UZS` / `soʻm`), 35 Expenses `1:5021`, 44 Difference `1:4704`, 71 Subscription tracker `1:4483`, 78 Currency converter `1:4159`, 17 Crypto chart `1:4792`, 31 Crypto Light `1:4837`, 32 Crypto Dark `1:4851`
- **Taymerlar va progress:** 89 Focus session `1:3304`, 52 Focus `1:4679`, 7 Stopwatch `1:7672`, 15 Pool total timer `1:4783`, 19 Breath `1:8982`, 40 Alarm `1:15792`, 90 Sleep tracker `1:3282`, 95 Sleep analyse `1:3592`, 48 Battery life `1:4572`, 74 Battery indicator `1:4325`, 68 Game progress `1:4507`, 57 Projects tracking `1:4536`, 99 Repetition `1:3316`, 2 Habit tracker `1:2803`, 85 Gym streak `1:3474`
- **Boshqaruv va harakatlar:** 8 Button styles `1:11614`, 67 Control centre `1:4340`, 43 Smart Home `1:15749`, 81 Smart lamp `1:4372`, 63 Smart desk `1:4412`, 92 Room temperature `1:3380`, 84 Home camera `1:3422`, 83 Authenticator `1:3367`, 6 Recorder `1:17384`, 76 Medications `1:3713`, 61 Feeding reminder `1:4402`
- **Matn va ma'lumot:** 5 Quote `1:5055`, 16 Quick note `1:10302`, 24 To-Do list `1:15909`, 27 Quiz card `1:14281`, 18 Translate `1:14296`, 13 Calendar `1:17273`, 11 Bento grid `1:14259`, 91 Hierarchy `1:3621`, 94 Balance (dizayn tamoyili) `1:3461`, 10 Weather `1:4758`, 26 Weather `1:4768`, 12 Flight number `1:2861`, 23 Flight `1:2847`, 30 Departures `1:4926`, 56 / 66 Favorite color `1:4499` / `1:4468`
- **Qolgan hammasi:** `1:61` da `get_metadata`.

**Brendli widgetlar faqat reel o'sha brend haqida bo'lsa, aks holda umumiy qilib qayta
quring:** 1 Ferrari, 9 McDonald's, 49 Stocks, 54 Movie recommendation, 55 / 64 Figma, 62
Airpods sound, 72 Watch details, 79 Layers, 80 / 87 X, 93 Typefully, 96 Slack, 65 TV remote,
59 Birthday reminder. Logotiplarni Lucide ikonka bilan, mahsulot rasmlarini gradient bilan,
yuzlarni gradient avatar bilan almashtiring. Hech qachon Apple logotipi yoki AirPods/Apple
mahsulot tasvirlari emas.

**Figma'siz.** Figma manbalari ulangan Figma akkauntini talab qiladi, bepul (Starter) Figma
tarifi esa juda kam MCP chaqiruviga ruxsat beradi, shuning uchun bir-ikki komponentdan keyin
tugashini kuting. Montajni to'xtatmang: `assets/base.css` dagi mos klassdan (kitdan k = 2,66
da qayta qurilgan) va oldindan qurilmaganlarining o'lchamlari uchun
`references/ios-components.md` dan foydalaning. Foydalanuvchiga qaysi komponentlar
Figma'dan, qaysilari ichki o'lchamlardan olinganini ayting.

## Har bir reel uchun ish tartibi

0. **Sozlash va jimliklarni kesish** (yuqoridagi bo'limlar). Quyidagi hamma narsa `cut.mp4`,
   `words_cut.json` va `segments.json` dan foydalanadi.
1. **Yuz kuzatuvi va kadrlar** (yuqorida).
2. **Layout reja.** Har bir beatga bitta qator: aytilgan so'zlar, uning komponenti,
   komponentning eng katta o'lchami (o'zbekcha matn bilan) va shu o'lcham ruxsat bergan
   layout (katta -> A/C/D, kichik yoki yo'q -> B). Xilma-xillik qoidalarini qo'llang, keyin
   `plan.json` ni `[[0,"B"],[2.165,"C"],...]` ko'rinishida yozing; har bir o'zgarish gap
   chegarasida, ideal holda aynan `segments.json` dagi jimlik kesish vaqtida (`at`), shunda
   morph jump cutni yashiradi.
3. **Har bir aytilgan narsani komponentga bog'lang:** tizim lahzalari (xabar, tanlov,
   sozlama, qaror, havola) -> iOS Kit; ma'lumot va holat (raqam, taymer, progress) ->
   widget to'plami. Bitta elementga bitta g'oya; ikkitasi faqat yonma-yon solishtirish
   uchun. O'ylab topilganlardan ko'ra montajning o'zidagi haqiqiy raqamlarni afzal ko'ring
   (davomiylik, olib tashlangan kesishlar, so'zlar soni, fayl hajmi).
4. **Komponentlar.** Figma bilan: `figma-design-to-code` MCP resursini bir marta o'qing,
   keyin tanlangan har bir variant id'sida `get_design_context` ni chaqiring (oq uchun
   yorug', video uchun qorong'i; `skillNames: resource:figma-design-to-code` bering).
   Skrinshot vizual maqsad; kod aniq to'ldirish, radius, padding, shrift va tracking'ni
   beradi. U ko'rsatgan resurslarni darhol `curl -L` bilan yuklab oling (URL'lar eskiradi);
   figma.com resurs URL'lari bloklangan bo'lsa, resursni CSS/SVG'da qayta yarating.
   Kompozitsiyada hech qachon figma.com URL'lariga havola qilmang. Figma'siz:
   `assets/base.css` + `references/ios-components.md`.
5. **Jonli HTML sifatida qayta quring**, k = 2,66 da. **Holatli boshqaruvlar (toggle,
   slider, segmented picker, tugmalar) eksport qilingan SVG emas, jonli element**, shunda
   tutqich sirpanadi va yo'l to'ladi. Namuna ilova ikonkalari Lucide belgili gradient
   plitkaga aylanadi (`<span class="ico" data-i="sparkles">`).
6. **`beats.html` ni yozing**, ish papkasida (`examples/claude-reel/beats.html` tuzilishini
   nusxalang): ixtiyoriy `<style>`, UI belgilash (har bir element `class="abs ..."` va
   `id` bilan, har bir animatsiyali element va subtitr `data-ui`), va dvigatel
   yordamchilari bilan GSAP beatlari bo'lgan bitta `<script>` (`tl`, `$`, `SMOOTH`,
   `SNAPPY`, `MORPH`, `BOUNCY`, `EXIT`, `hide`, `blurIn`, `press`, `typeInto`, `counter`).
   Barcha namuna matnlarini reelning o'zbekcha so'zlari bilan almashtiring
   (`references/uz-ui-matnlar.md`); o'ylab topilgan raqamlar `ILLUSTRATIVE` bo'lib qoladi.
7. **Subtitrlar** avtomatik ("O'zbekcha matn: subtitr va UI" bo'limi). Yaxshiroq bo'lish
   uchun `phrases.txt` yozing (har qatorda bitta ibora, aytilgan aniq so'zlar tartibda).
   Joylari: A da karta tepasida, C da ostida, D da pufakcha yonida, B da ko'krakda. Har bir
   ibora xiralikdan kiradi, so'zlar aytilganda to'qlashadi va har qanday layout morphidan
   oldin chiqib ketadi.
8. **Yig'ish va tekshirish:** `node $SK/scripts/inject.mjs . beats.html`, keyin
   `node $SK/scripts/check.mjs . <snapshot vaqtlari>`. Har bir to'qnashuvni tuzating,
   renderdan oldin har bir snapshotga qarang. Snapshotlarda o'zbekcha matn sig'ishini va
   ʻ/ʼ to'g'ri ko'rinishini ham tekshiring.
9. Shriftlar: o'rnatilgan bo'lsa SF Pro, aks holda Inter (template uni
   `node_modules/@fontsource/inter` dan yuklaydi, lotin + kirill). SF Symbol nomlari mos
   Lucide ikonkaga aylanadi.
10. Videoda kredit matni yo'q. Community litsenziyasi muallifni ko'rsatishni so'rasa, post
    tavsifi uchun bir qatorli kreditni taklif qiling.

## Prujinalar (uslubning yadrosi)

GSAP'da tayyor prujina yo'q, shuning uchun bu ease ishlatiladi (`assets/engine.js` da allaqachon
bor). `response` soniyalardagi davr, `damping` 1 = sakrashsiz (SwiftUI `bounce = 1 - damping`).
Tween davomiyligi `response * 1.6`, shunda u to'liq o'rnashadi.

```js
function spring(response = 0.5, damping = 1, duration = response * 1.6) {
  const w = 2 * Math.PI / response, z = damping;
  const wd = w * Math.sqrt(Math.max(1e-6, 1 - z * z));
  return t => {
    if (t >= 1) return 1;
    const T = t * duration;
    if (z >= 1) return 1 - Math.exp(-w * T) * (1 + w * T);
    return 1 - Math.exp(-z * w * T) * (Math.cos(wd * T) + (z * w / wd) * Math.sin(wd * T));
  };
}
const sp = (r, d) => ({ ease: spring(r, d), duration: r * 1.6 });
const SMOOTH = sp(0.5, 1.0);   // standart: kirishlar, siljishlar, varaqlar
const SNAPPY = sp(0.35, 0.85); // bosishlar, pill'lar, toggle'lar, kichik UI
const MORPH  = sp(0.55, 0.92); // shakl o'zgarishlari (bildirishnoma <-> widget <-> pill, layout o'zgarishlari)
const BOUNCY = sp(0.5, 0.62);  // reelga BITTA asosiy lahza, maksimum
// gsap.to(el, { y: 0, ...SMOOTH })
```

Chiqishlar tezroq va sakrashsiz: 0,2-0,25 s `power2.in` bilan, yoki kirish yo'li bo'ylab
teskari.

## Harakatlar kutubxonasi

| Harakat | Retsept | Qayerda |
|---|---|---|
| **Layout morph** | Spiker kartasi to'rtburchagi + radius + video ramkasi birga MORPH'da (A <-> B <-> C <-> D); eski UI 0,15 s oldin chiqadi, yangisi 0,08 s keyin kiradi | Gap chegaralari, ochilishlar, to'liq ekranli beatdan keyin keladigan katta UI |
| **Ko'krak paneli (faqat B)** | Kichik qorong'i material panel (<= ~420px baland) pastdan 40px ko'tarilib ko'krak zonasiga SMOOTH'da keladi, ichi xiralikdan kiradi; pastga ketadi | Havola paneli, bitta tugma, bitta qator, to'liq ekranli video ustida 2-3 bandli ro'yxat |
| **Banner tushishi** | Kit bildirishnomasi y -300 dan o'z joyiga SMOOTH'da, tushganda soyasi to'liq o'sadi; yuqoriga ketadi | Xabarlar, eslatmalar, hook |
| **Island morph** | Kapsula (~420x116) prujinada ochilib (width, height, radius bitta MORPH tweenda) karta yoki widgetga aylanadi; ichi shakl o'rnashgandan 80 ms keyin xiralikdan kiradi; xuddi shunday yopiladi. Katta kartaga ochilsa, beat karta layoutda | Asosiy ochilish |
| **Bildirishnoma -> widget** | Bildirishnomani bosing (scale .96), ichi xiralashib ketadi, keyin aynan shu quti widget o'lchami va radiusiga MORPH bo'ladi, widget to'ldirishi paydo bo'ladi | Tafsilotga kirish |
| **Manbadan zoom** | Plitka o'z joyidan kartani to'ldirgancha kattalashadi (mos geometriya), radiusi kartanikiga kichrayadi | Ilova, rasm yoki elementni ochish |
| **Alert chiqishi** | Sahifa pardasi .25 s da `rgba(0,0,0,.20)` ga; alert scale 1,15, opacity 0 dan 1 ga SMOOTH'da; yopish = scale .95 + .2 s fade. Faqat karta layout, hech qachon yuz ustida emas | Qarorlar, tasdiqlar |
| **Varaq (sheet)** | Karta pastdan detentgacha SMOOTH'da ko'tariladi, qatorlari bilan o'sadi. A da oq zonaga ko'tariladi; D da spiker pufakchasi yonida butun sahifani egallashi mumkin | Ro'yxatlar, sozlamalar, tafsilot |
| **Toggle** | Tutqich 20pt x k SNAPPY'da sirpanadi va sirpanish o'rtasida ~15% kengayadi; yo'l yashilga o'tadi | Nimanidir yoqish |
| **Slider** | To'ldirish va tutqich birga SMOOTH'da harakatlanadi, aytilgan qiymatga tushadi | Miqdorlar, darajalar |
| **Segment almashishi** | Tanlangan pill keyingi segment ostiga SNAPPY'da sirpanadi; yozuvlar qalinligini almashtiradi | A va B |
| **Bosish** | scale 1 -> .96 (70 ms) -> 1 SNAPPY'da, 20% yorug'lik, soya qisqarib qaytadi; ixtiyoriy teginish doirasi (oq 25%, 90px) bosishda paydo bo'ladi | Har qanday bosish |
| **Xabar yuborish** | Pufakcha matn maydonidan SMOOTH'da ko'tariladi, keyin ostida "Yetkazildi" paydo bo'ladi | Chat, AI javoblari |
| **Yozish** | Matn maydoni ~18 belgi/s tezlikda yozadi; yuborish tugmasi SNAPPY'da chiqadi | Promptlar, qidiruv, havolalar |
| **Raqam aylanishi** | Overflow-hidden ustunlarda 0-9 raqam lentalari SNAPPY'da sirpanadi, ~40 ms kechikish bilan; yangi bosh ustunlar 0 kenglikdan o'sadi | Narxlar, sanoqlar, taymerlar |
| **Progress halqa / bar** | To'ldirish SMOOTH'da, aynan aytilgan raqamda tugaydi; har yangi qiymat qayta yo'naltiradi | Foizlar, maqsadlar |
| **Kontekst ko'tarilishi** | Element 1,04 ga kattalashadi, soyasi kattalashadi, sahifa kulrang parda ostida 20px xiralashadi, undan kitning kontekst menyusi prujinada chiqadi | Variantlar, solishtirish |
| **Re-hook** | Yumshoq push-in va faqat subtitrlar bilan B ga morph (yoki bitta kichik pill), yoki spiker kartasi tiniq qolgan holda oq sahifa parda ostida xiralashadi va uning yonida bitta sarlavha xiralikdan kiradi | "Lekin eng zo'ri hali oldinda" |
| **Xiralikdan matn** | `opacity 0, y 24, filter blur(12px)` dan tiniqqa, SMOOTH, 40-60 ms kechikish | Sarlavhalar, kalit iboralar |
| **Belgi sakrashi** | Ikonka scale .5 -> 1 BOUNCY'da, bir marta | Bitta loyiq lahza |
| **Fade bilan ko'chirish** | So'nadi, ko'chadi, paydo bo'ladi, agar ko'chishning o'zi hech narsani anglatmasa | Beatlar orasida joy almashtirish |

Bitta kamera tili: har qanday layout ichida yumshoq push-in (masshtab 1 -> 1,06 beat davomida,
chiziqli); whip pan, silkinish, glitch yoki RGB split yo'q. Ketma-ket jimlik kesilgan
segmentlarda push-in masshtabini almashtirish (1,00 / 1,04) jump cutlarni yumshatadi.

## Joylashuv va temp

- **1-kadr allaqachon harakatda:** UI o'lchami talab qilgan layoutda prujinada kirmoqda,
  spiker allaqachon ko'rinib turibdi.
- **Har bir aytilgan narsaga bitta element, o'z so'zida.** Otda kiradi, fe'lda harakat
  qiladi (o'zbekchada fe'l gap oxirida). Keyingi narsa uchun joriy obyektni almashtirish
  o'rniga qayta yo'naltiring.
- UI o'lchami layout oilasini, xilma-xillik qoidalari esa aynan qaysi biri ekanini
  belgilaydi. Yuz xavfsiz qutisi har bir layoutda va har bir kadrda taqiqlangan zona.
  Videosiz: kompozitsiyani vertikal markazlang.
- Katta morphdan keyin 4-6 kadr sukunat qoldiring, shunda u o'qiladi.
- Bir vaqtda maksimal ikkita element harakatda (layout morph bittaga hisoblanadi); qolgan
  hamma narsa qimirlamaydi.

## Haqqoniylik qoidalari

- Maketlar umumiy tizim uslubidagi UI: Apple logotipi yo'q, haqiqiy Apple ilova ikonkalari,
  skrinshotlari, fon rasmlari yoki mahsulot renderlari yo'q, Apple bu videoni yaratgan yoki
  qo'llab-quvvatlaydi degan taassurot yo'q.
- Haqiqiy faktlarga haqiqiy dalil kerak (muhokama qilinayotgan mahsulotning haqiqiy
  skrinshoti), karta ichiga joylangan va o'sha kuni manba bilan tekshirilgan.
- O'ylab topilgan raqamlar va odamlar namuna bo'lib qoladi; o'lchanmagan ko'rsatkichlarni
  `ILLUSTRATIVE` deb belgilang.
- Komponentning namuna matnini ("Notification Title", widget raqamlari) hech qachon haqiqiy
  deb ko'rsatmang; doim almashtiring.
- Subtitrda faqat aytilgan so'zlar: ASR noaniq eshitgan ism yoki raqamni o'zingizdan
  to'ldirmang, foydalanuvchidan so'rang.

## Render

```bash
node $SK/scripts/inject.mjs . beats.html          # -> comp.html
node $SK/scripts/check.mjs . 0.5,2.4,8.6,16.5     # "checkFace: all clear" chiqishi shart
node $SK/scripts/render.mjs . 2                    # -> out/00000.jpg ... (workerlar = CPU yadrolari)
python3 $SK/scripts/mix_sfx.py cut.mp4 sfx_events.json $SK/assets/sfx mix.wav
ffmpeg -v error -y -framerate 30 -i out/%05d.jpg -i mix.wav -map 0:v -map 1:a \
  -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart reel.mp4
```

Keyin topshirishdan oldin ko'rib chiqing: ~40 ta kadrni (har bir beat boshi, morph o'rtalari,
jump cutlar, birinchi va oxirgi kadr) kontakt varaqlariga yig'ing va ularga qarang. 0-kadr
allaqachon harakatni ko'rsatishi kerak, hech narsa to'satdan paydo bo'lmasligi kerak,
subtitrlar so'zlarga mos bo'lishi kerak (o'zbekcha imlo bilan: oʻ, gʻ, ʼ) va har bir element
o'qiladigan bo'lishi kerak (oq ustida soya, video ustida qorong'i material). Render taxminan
har bir worker uchun kadriga 0,1-0,2 s oladi. Foydalanuvchiga jimlik kesishdan oldingi va
keyingi davomiylikni ayting; agar ularga faqat qisqartirilgan klip kerak bo'lsa, u `cut.mp4`.

`renderAt(t)` to'xtatilgan vaqt chizig'ini izlaydi va video kadri `t` ni almashtiradi,
shuning uchun istalgan kadrni istalgan tartibda render qilish mumkin; `render.mjs` har bir
workerni boshlang'ich kadrigacha "isitadi", shunda tweenlar boshlang'ich qiymatlarini
tartibda yozib oladi.

## Tovush xaritasi (`assets/sfx` ichida)

Apple uslubidagi tovush sokin va qisqa. `mix_sfx.py` signallarni ovozdan 8-12 dB pastda
saqlaydi va miksni hech qachon ovozdan baland cho'qqiga chiqarmaydi. `sfx_events.json` ni
kesilgan vaqt chizig'ida `[[vaqt, signal], ...]` ko'rinishida yozing:

| Ko'rinadigan voqea | Signal |
|---|---|
| 1-kadr / banner tushishi | `pop` (yumshoq), zarba emas |
| Morph / varaq / layout o'zgarishi | `swish`, past va qisqa |
| Bosish, toggle, segment | `click` |
| Raqam aylanishi, yozish | `tick`, har ~0,3 s da bittadan |
| Alert chiqishi, karta kirishi | `pop` |
| Asosiy lahza | `ding`, reelga bir marta |

Jimlik kesishni yashirish uchungina unga SFX qo'ymang; kesishlar 10 ms audio fadelar va
vizual harakatlar bilan yashiriladi.

## Tuzoqlar

- Jimlikni juda qattiq kesish portlovchi undoshlar va nafasni kesib qo'yadi; birikma
  chopilgandek eshitilsa, hammadan oldin `pad` ni oshiring. O'zbekchada so'z oxiridagi
  qo'shimchalar (-dir, -miz, -lar) ayniqsa tez yutiladi.
- Faqat jimlik detektori past ovozli so'zlarni kesadi; doim so'z vaqt chizig'idan kesing,
  detektorni faqat qo'shimcha tekshiruv sifatida ishlating.
- Subtitrlar va beatlar `words_cut.json` dan foydalanishi kerak; xom klip vaqtlari birinchi
  kesishdan keyin siljiydi.
- **Whisper o'zbekchada gallyutsinatsiya qilishi mumkin:** jim joylarda takrorlanuvchi yoki
  aytilmagan iboralar (ko'pincha "Rahmat", "Obuna boʻling"). `vad_filter` va
  `condition_on_previous_text=False` buni kamaytiradi, lekin transkriptni ovoz bilan
  solishtiring; aytilmagan so'zlarni o'chiring (aks holda silence_cut ularning "ovozini"
  saqlab qoladi).
- **Whisper ba'zan kirill yozuvida yoki ruscha tarjima bilan javob beradi.** Kirill
  avtomatik lotinga o'giriladi, lekin butun gap ruschaga tarjima qilingan bo'lsa, `lang uz`
  ekanini va prompt lotincha o'zbekcha ekanini tekshiring, kerak bo'lsa `large-v3` ga o'ting.
- Apostrof turlari aralashib ketadi (`'`, `‘`, `’`, `` ` ``). Ekranda faqat `ʻ` (oʻ, gʻ) va
  `ʼ` (tutuq). `inject.mjs` subtitrlarni to'g'rilaydi, `beats.html` dagi UI matnini esa siz
  to'g'ri yozasiz.
- Python skriptlariga yangi JSON yozsangiz, `encoding='utf-8'` bilan oching; Windows'da
  standart kodlash cp1252, u ʻ/ʼ ni buzadi.
- Full-screen video ustidagi katta UI tiqilinch ko'rinadi va yuz bilan to'qnashadi;
  widgetlar, varaqlar, ro'yxatlar va alertlar doim karta layoutda.
- Har kichik beatda to'liq ekran hamma joyda pastki karta kabi zerikarli; B ni qisqa urg'u
  sifatida saqlang.
- Bitta karta holatini butun reel davomida ushlab turish ham zerikarli; kontent imkon
  bersa A, C va D ni almashtiring.
- Tinch holatda yuzdan uzoqda turgan komponent prujina o'rtasida (overshoot) yoki morph
  o'rtasida, jumladan layout morph o'rtasida yuzni kesib o'tishi mumkin; `checkFace` oraliq
  vaqtlarda ham ishlashi kerak.
- Odamlar harakatlanadi: birinchi soniyada pastda turgan yuz keyinroq ko'tarilishi mumkin,
  jump cutlar uni bir zumda siljitadi. Bitta kadr emas, butun beat bo'yicha yuz kuzatuvidan
  foydalaning.
- Push-in va layout o'zgarishlari yuz qutisi o'lchamini o'zgartiradi; uni hech qachon
  qat'iy layout konstantalaridan emas, video elementining jonli to'rtburchagidan hisoblang.
- B da yorug' material panellar video ustida rangsizlanadi; fon yorug' bo'lsa qorong'i
  material va xiralashtirish qatlamini ishlating.
- MediaPipe pip paketi modelsiz kelishi mumkin; standart OpenCV orqali YuNet.
- Kitning bildirishnoma materiali (`rgba(245,245,245,.4)` + blur) oq ustida yo'qolib
  qoladi; yuqoridagi yorug' materialni ishlating.
- Oq ustidagi oq kartalar soya va chegarasiz yo'qoladi; snapshotlarda tekshiring.
- `backdrop-filter` faqat o'sha stacking context'dagi orqa narsani xiralashtiradi; videoni
  shisha bilan bir kompozitsiyada saqlang.
- Katta elementlarda `filter: blur()` ni animatsiya qilish renderni sekinlashtiradi;
  blur-in'ni matn va kichik kartalarda saqlang, sahifani esa bitta qatlam sifatida
  xiralashtiring/pardalang.
- Width, height va radius turli ease ishlatsa, morphlar noto'g'ri ko'rinadi; bitta tween.
- Keyinroq kiradigan har qanday narsa `gsap.set` da `opacity:0` dan boshlanishi kerak,
  aks holda seek paytida yaltirab chiqadi.
- Inline-block so'zlar bo'shliqlarini yo'qotadi; ularga kichik gorizontal margin bering.
- Raqam aylanishidagi bosh ustunlar 0 kenglikdan boshlanadi, aks holda "0%" "00%" bo'lib
  ko'rinadi.
- Figma skrinshotini yoki eksport qilingan PNG'ni komponent sifatida qo'ymang: u animatsiya
  qila olmaydi va uning namuna matni (inglizcha) ovozga mos kelmaydi. Qayta quring.
- Hamma joyda sakraydigan prujinalar uni iOS emas, o'yinchoqdek his qildiradi. Reelga bitta.
- Videoda hech qachon kredit yoki muallif matni yo'q.
- `filter: blur()` ni hech qachon overshoot qiladigan prujina (SNAPPY, MORPH, BOUNCY) bilan
  tween qilmang: 100% dan o'tganda qiymat manfiy bo'ladi, brauzer `blur(-0.3px)` ni rad
  etadi va blur yarim yo'lda qotib qoladi. Filtrli har qanday narsa uchun SMOOTH yoki
  `spring(r, 1)`.
- Bitta elementning bitta xususiyatidagi ikkita tween vaqt bo'yicha ustma-ust tushmasligi
  kerak (0,56 s fade-in va 0,3 s keyin boshlanadigan fade-out): seek paytida avvalgi tween
  oxirida tugaydi va element abadiy ko'rinib qoladi. Kirishlarni elementning ekrandagi
  vaqtidan qisqa qiling yoki opacity'ni alohida qisqa tweenga ajrating.
- Ikki material orasida morph bo'layotgan quti (qorong'i shisha -> oq widget) xira kulrangdan
  o'tadi; sekinroq shakl morphi bilan birga to'ldirishini ~0,3 s da `power2.out` bilan
  paydo qiling.
- Keyingi layout joyiga qo'yilgan subtitr yoki UI karta hali morph bo'layotganda yuzni kesib
  o'tishi mumkin; ularni morph boshlanganidan taxminan 0,35 s keyin kiriting va eski
  layoutning subtitrlarini undan 0,14 s oldin tozalang.
- Yangi Chromium versiyalari "eski headless" rejimini olib tashlagan; `scripts/browser.mjs`
  `chrome-headless-shell` yoki `CHROME_PATH` ga o'tadi.
