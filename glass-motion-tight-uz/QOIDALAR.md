# Apple Motion: qoidalar

Bu Xeronza'ning iOS glass uslubidagi reel montaji. Foydalanuvchi bilan **o'zbek tilida**
gaplashing. Subtitr va UI matnlari adabiy o'zbek tilida, lotin yozuvida, `oʻ`/`gʻ` (U+02BB)
va tutuq belgisi `ʼ` (U+02BC) bilan.

**Ishni boshlashdan oldin `GOYALAR.md` ni o'qing.** Unda foydalanuvchining avvalgi g'oyalari
va tuzatishlari bor.
**Foydalanuvchi yangi g'oya, tuzatish yoki istak aytsa, uni sanasi bilan `GOYALAR.md` ga
yozing.** Doimiy qoida bo'lsa, shu faylni ham yangilang. Barcha bilim shu papkada saqlanadi.

Texnik qo'llanma (sozlash, transkripsiya, layoutlar, prujinalar, render, tuzoqlar):
`skill\SKILL.md`. Skill papkasi = `C:\Users\IZZER\Documents\Claude Brain\Apple Motion\skill`
(buyruqlardagi `$SK`). Yo'lda bo'shliq bor, har doim qo'shtirnoq ichida yozing.

## Foydalanuvchi qoidalari (buzilmaydi)

1. **Boshi to'liq ekranda (B).** Hook kamida birinchi gap(lar)da to'liq ekran; UI bosh
   tepasidagi kichik pill (holatlari gapga qarab o'zgaradi). (PR1 v2, 2026-11-20)
2. **Oxirida akkauntlar:** Telegram kanal **@XeronzaAI**, Instagram **@xeronza.ai**.
   "Telegram kanalimga tashlab qo'yaman" -> @XeronzaAI kartasi; "linki profilimda" ->
   @xeronza.ai havola tugmasi; yakunda ikkala akkaunt + Layk / Obuna tugmalari.
   Telegram va Instagram uchun haqiqiy logolar (8-qoida, 2026-11-23 dan). Foydalanuvchining
   surati avatar sifatida ishlatilmaydi.
3. **Subtitr aytilgan so'zga mos.** Foydalanuvchi bergan matn taxminiy bo'lishi mumkin: matnni
   ovozda aytilganiga moslang, imlo xatolarini tuzating. Noaniq eshitilgan so'zlarni
   foydalanuvchiga alohida ro'yxat qilib ayting.
4. **Yuz hech qachon to'silmaydi.** `check.mjs` `checkFace: all clear` demaguncha render yo'q;
   snapshotlarni ko'zdan kechiring.
5. **Asl videoga tegilmaydi.** Natija asl video yoniga `<nom>_reel_uz.mp4`, keyingi
   tuzatishlar `<nom>_reel_uz_v2.mp4`, `_v3`... Eski versiya o'chirilmaydi.
6. **Video allaqachon kesilgan bo'lsa yoki kesish nuqtasida ovoz baland bo'lsa**
   (`check_cuts.py` > -45 dB), jimlikni kesmang: tabiiy nutq afzal.
7. **Ssenariy bo'lsa,** birinchi gapini whisper promptiga bering; bo'lmasa `large-v3`
   promptsiz, noaniq bo'laklarni oldingi gap prompti va `tr` bilan qayta tanitish.
8. **Haqiqiy ilova ikonkalari.** Reelda ilova, servis yoki repo nomi aytilsa, uning o'z
   logotipi/ikonkasi internetdan topib qo'yiladi (repo `assets`, `github.com/<org>.png`,
   simple-icons). Telegram/Instagram ham haqiqiy logolar bilan (2-qoidadagi "Lucide plitka"
   o'rniga). Logo topilmasa: monogram plitka. Odamlarning suratlari ishlatilmaydi.
   (1123.MP3, 2026-11-23)
9. **Faqat ovoz berilsa** -> spikersiz, butun kadr oq sahifadagi animatsiya; subtitr tepada.
   Referens video berilsa, undan faqat mazmun (qaysi ilovalar, linklar) olinadi, dizayn
   o'zimizniki.

## Ish tartibi (qisqa)

1. Ish papkasi qisqa yo'lda: `$env:TEMP\<nom>` (uzun yo'lda Python/ffmpeg ishlamaydi).
   `raw.mp4` ga nusxa, `npm i gsap@3.12.5 lucide-static@0.400.0 playwright@1.47.2 @fontsource/inter@5.0.18`,
   `model\yunet.onnx` ni `models\` ga nusxalang. `$env:PYTHONUTF8 = "1"`.
2. `transcribe_uz.py` (large-v3, ~3 GB disk) -> `script.txt` (aytilgan matn, to'g'ri imlo) ->
   `align_script.py` -> `refine_words.py` -> `silence_cut.py` -> `face_track.py` -> kadrlar.
3. Layout reja (`plan.json`), `beats.html`, `phrases.txt`, `sfx_events.json`; kerak bo'lsa
   `options.json` (spiker kameraga yaqinlashsa: `{"CARD":{"A":{"x":48,"y":930,"w":984,"h":942,"r":66}},"CAPTION":{"A":736}}`).
   Namuna: `namunalar\PR1\`.
4. `inject.mjs` -> `check.mjs` (snapshotlar) -> ko'rib chiqish -> `render.mjs . 8` ->
   `mix_sfx.py` -> ffmpeg encode -> kadrlar bo'yicha tekshirish.
5. Foydalanuvchiga: fayl yo'li, layout jadvali, noaniq so'zlar ro'yxati.

## Ikki uslub

Bu papka **Apple Motion** (iOS glass, oq sahifa) uslubi uchun. Yashil subtitrli uslub
`..\yashil edit` papkasida, uning o'z qoidalari bor (8-qoidasi foydalanuvchi istagi bilan
o'zgarishsiz qoldi). Apple Motion faqat foydalanuvchi uni aniq so'raganda ishlatiladi
("Apple Motion", "iOS uslubi", "glass motion"); uslub aytilmasa, so'rang.
