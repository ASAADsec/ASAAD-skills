# Apple Motion: g'oyalar va tuzatishlar jurnali

Yangi g'oyalar tepaga yoziladi. Format: sana, foydalanuvchi nima dedi (qisqa), nima qilindi yoki
nima qilish kerak. Doimiy qoidalar `QOIDALAR.md` ga ham ko'chiriladi.

---

## 2026-11-24: 1124.MP3, "boyagidek" -> 3 ta token tejaydigan skill (30 s)
- Foydalanuvchi: "xuddi boyagidek video montaj qilib ber", referensdan "faqat logo va skillar nima
  qilishini ol". 1123 uslubi tasdiqlandi -> **faqat ovoz + referens = shu shablon** (dock, hero
  repo kartasi, har skillga o'z vazifasini ko'rsatadigan UI, haqiqiy logolar).
- Referensda 4 ta plagin (Headroom, Graphify, CodeBurn, Ponytail), ovozda 3 tasi aytildi: faqat
  aytilganlari qo'yildi. Logolar: Graphify `github.com/Graphify-Labs.png`, CodeBurn
  `assets/logo.png`, Ponytail `assets/logo.png` (5422 px, kichraytirildi).
- Sahnalar: Graphify -> tugunlar o'sadigan graf, "hammasini qayta o'qish" chiziladi, faqat kerakli
  yo'l yashil; 70% hisoblagich. CodeBurn -> qorong'i token paneli (qayerga ketdi), limit slider +
  toggle'lar. Ponytail -> 8 qatorli kod 1 qatorga yig'iladi; Aniqlik 100% / Token sarfi 100->50%,
  "-50%" (BOUNCY + ding).
- Ovozda CTA yo'q edi -> 1,2 s jim qo'shilib, oxirida akkauntlar kartasi (2-qoida). Subtitr
  `#caps` opacity bilan yashirildi.
- Tuzoq yana chiqdi: bir elementga kirish (SMOOTH 0,8 s) chiqish tweeni bilan ustma-ust tushsa,
  element yo'qolmaydi. Kirishni qisqa opacity + alohida y tween qiling.
- Katta raqamda `letter-spacing:-4px` minglik bo'shliqni yeydi -> "1,24 mln" kabi yozing.
- Natija: `C:\Users\IZZER\Videos\AI insta\Skill\1124_reel_uz.mp4`; ish fayllari `namunalar\1124-token-skills\`
- Noaniq: "Testlarda [?] 70%" (whisper: "Joykelkandi / Joey Kirklandi", subtitrga qo'yilmadi),
  "butun chatning grafikasini", "chatlaringiz tokenlarini".

## 2026-11-23: 1123.MP3, faqat ovoz -> to'liq ekran animatsiya ("5 ta bepul skill")
- Foydalanuvchi: "shu ovozli faylda to'liq full ekran animatsiya qil", referens video berdi:
  "1:1 bo'lmasin, internetdan ilovalarning **o'z ikonkalarini** topib qil, dizayn o'zimizning tilda,
  referensdan faqat logo, link va shu kabilarni ol".
- **Yangi qoida (QOIDALAR.md 8):** ilova/mahsulot haqida gap ketsa, uning **haqiqiy ikonkasi**
  ishlatiladi (Lucide plitka emas). Manbalar: repo ichidagi `logo/icon/favicon` fayllari
  (GitHub API `git/trees/HEAD?recursive=1`), `github.com/<org>.png`, simple-icons (Claude, Telegram,
  Instagram, GitHub). Bu safar: HyperFrames, Remotion, Taste Skill, impeccable, Claude, GitHub,
  Telegram, Instagram. Emil Kowalski uchun logo yo'q -> "EK" monogram. Shaxs suratlari ishlatilmadi.
- Videosiz rejim: dvigatel o'zgartirilmadi. `frames/` = 1411 ta oq 16px kadr, `face.json` yuzi kadr
  tashqarisida, `plan.json` = `[[0,"A"]]`, `#card` yashirin, subtitr `options.json` `CAPTION.A:176`
  (tepada). UI so'z vaqtlariga `at('soʻz', keyin)` yordamchisi bilan bog'landi (`REEL.PHRASES` dan).
- Uzluksiz element: pastda 5 uyali dock, har ilova nomida uning ikonkasi uyaga tushadi, "Bepul · n/5".
  "Beshalasini ham o'rnatsangiz" da dock tepaga ko'tariladi, o'rnatish progressi, "O'rnatildi"
  (yagona BOUNCY + ding).
- Transkripsiya saboqi: whisper birinchi o'tishda butun gapni tashlab ketdi ("Qiyshiq joylarni topadi
  va uni to'g'irlaydi", 23,96-25,96 s). 2 s dan uzun "pauza" bo'lsa, o'sha bo'lakni alohida
  `vad_filter=False`, `word_timestamps=True` bilan qayta taniting. `python -I` PYTHONUTF8 ni
  o'chiradi: `python -X utf8` ishlating.
- Natija: `C:\Users\IZZER\Videos\AI insta\Skillsiz montaj qilmas\1123_reel_uz.mp4` (47 s)
- Ish fayllari: `namunalar\1123-skills\` (beats, phrases, script, sfx, ikonkalar)
- Noaniq so'zlar: "qatʼiy buyruqlar" (whisper: "ucho qatlik / 3 katlik"), "istaysizmi"
  (yoki "eslaysizmi"), "AI qilgani", "Kadrini", "Silliqlik, [nima?], tezlik" (o'rtadagi so'z
  subtitrga qo'yilmadi). Aytilgan "62 ming" yulduz; HyperFrames'da hozir ~88 ming.

## 2026-11-22: Skillsiz montaj qilmas / PR1.mp4 (3,5 s hook)
- Foydalanuvchi faqat video yubordi; uslub so'raldi -> "Apple Motion".
- Gap (ovozdan tiklandi, uz/ru/tr tanish solishtirildi): "Bu 5 skillsiz men AIʼda hech qachon video
  montaj qildirmas edim." Noaniq: "men AIʼda" (whisper: "mi eyayda"), "5" (ruscha tanish: "besh").
- Juda qisqa video -> butunlay to'liq ekran (B), layout almashmaydi. Bosh tepasida yorqinroq
  qorong'i shisha karta: "0 -> 5 ta skill" hisoblagichi, 5 ta rangli skill plitkasi birma-bir,
  "video montaj" so'zida sarlavha "AI video montaj" ga, "qildirmas edim" da yashil ✓ (BOUNCY + ding).
- Saboq: qorong'i fonda (qorong'i xona) `.dmat` juda xira; to'ldirishni `rgba(58,58,62,.62)`,
  chegarani 1,5px `rgba(255,255,255,.2)` qilish kerak bo'ldi.
- Natija: `C:\Users\IZZER\Videos\AI insta\Skillsiz montaj qilmas\PR1_reel_uz.mp4`
- Ish fayllari: `namunalar\Skillsiz-PR1\`

## 2026-11-20: Ikki uslub
- `yashil edit\QOIDALAR.md` dagi 8-qoida ("glass-motion-tight skillini ishlatmang") o'zgartirilmasin,
  dedi foydalanuvchi ("Yo'q, qolsin").
- Demak: Apple Motion faqat foydalanuvchi uni aniq so'raganda ishlatiladi ("Apple Motion", "iOS uslubi",
  "glass motion"). Uslub aytilmasa, so'rang.

## 2026-11-20: Bilim qayerda saqlanadi
- Foydalanuvchi: "Qoidalarni shu bo'limga export qil, 'Apple Motion' papka och, kerakli narsalarni
  ko'chir, keyingi qoidalarni ham shu yerda yozib borasan."
- Hammasi `Documents\Claude Brain\Apple Motion` ga ko'chirildi: skill, model, namunalar, qoidalar.
- Bundan buyon Apple Motion uslubidagi barcha qoida va g'oyalar **shu papkada** yangilanadi.

## 2026-11-20: PR1.mp4, v2
- Foydalanuvchi: "Boshi full screenda bo'lsin" va oxiriga "@XeronzaAI - telegram,
  @xeronza.ai Instagram".
- Qilindi: 0–7 s to'liq ekran, bosh tepasida pill ("montaj qilinmoqda" -> "PR1.mp4 yuklandi" ->
  "Joylashga tayyor" ✓). Oxirida @XeronzaAI Telegram kartasi, @xeronza.ai havola tugmasi,
  yakunda ikkala akkaunt + Layk / Obuna. O'rta qismlar o'zgarmadi.
- Natija: `C:\Users\IZZER\Videos\AI insta\claude montaj boslagan\PR1_reel_uz_v2.mp4`
- Ochiq savol: "kanalimga obuna bo'lasiz" qaysi akkaunt? Hozircha ikkalasi ko'rsatilgan.

## 2026-11-20: PR1.mp4, v1
- Foydalanuvchi: "Buni qilib ber" (ssenariysiz, 36,4 s).
- `large-v3` bilan transkripsiya, matn ovozdan tiklandi; oxirgi gap turkcha tanish bilan
  solishtirib aniqlandi. Noaniq: "bitta skill", "o'sha yerga", "layk bosib", "obuna bo'lasiz deb",
  "pulga sotyapti".
- Jimlik deyarli yo'q, kesish nuqtasi so'zni qirqardi -> kesilmadi (faqat oxiridagi 0,24 s).
- Spiker kameraga yaqinlashadi -> pastki karta pastroq, subtitr yuqoriroq (`options.json`).
- Natija: `...\claude montaj boslagan\PR1_reel_uz.mp4`

## 2026-10-26: test.mp4 (birinchi sinov)
- Foydalanuvchi: "bu skillni uzbek tiliga moslash kerak!" -> `glass-motion-tight-uz` yaratildi
  (faster-whisper uz, ssenariyni moslash, o'zbek imlosi, kirill shriftlari, o'zbekcha UI atamalari).
- test.mp4 (20 s) matn bilan berildi, "kesilgan allaqachon" -> jimlik kesilmadi.
- Matn ovozga moslandi ("2:" -> "2-qadam:", "bir skill" -> "bittagina skill").
- Natija: `C:\Users\IZZER\Videos\AI insta\Mataj\test_reel_uz.mp4`

## Keyinroq uchun g'oyalar (hali qilinmagan)
- "Obuna" tugmasi faqat bitta akkauntga bog'lansinmi, aniqlashtirish.
