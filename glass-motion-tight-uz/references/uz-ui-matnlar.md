# O'zbekcha UI matnlari va yozuv qoidalari

Reel ichidagi barcha UI matnlari (bildirishnoma, tugma, varaq, holat, maydon) o'zbek tilida,
lotin yozuvida yoziladi. iOS'ning o'zbekcha tarjimasidagi atamalarga yaqin turing; quyidagi
jadval eng ko'p kerak bo'ladiganlari. Matn har doim reeldagi gapga mos bo'lsin: jadvaldagi
so'z tayyor shablon emas, gapirilgan so'zni ishlating.

## Imlo

| Qoida | To'g'ri | Noto'g'ri |
|---|---|---|
| oʻ, gʻ: U+02BB (ʻ) | `oʻzbek`, `togʻ`, `Oʻzbekiston` | `o'zbek`, `o‘zbek`, `o`zbek` |
| Tutuq belgisi: U+02BC (ʼ) | `maʼno`, `taʼlim`, `sunʼiy`, `Claudeʼga` | `ma'no`, `ta’lim` |
| sh, ch, ng: ikki harf | `shaxsiy`, `chiqish` | — |
| Bosh harf: faqat gap boshi va atoqli otlar | `Sozlamalar`, `Yangi xabar` | `Yangi Xabar` |
| Katta harf bilan `oʻ` | `Oʻchirish`, `OʻRNATISH` (CSS uppercase ham shunday qiladi) | `O'CHIRISH` |

`inject.mjs` subtitrlarda `o'`/`g'` va so'z ichidagi apostrofni avtomatik to'g'rilaydi. UI
matnini `beats.html` ga o'zingiz yozasiz, shuning uchun u yerda ʻ va ʼ ni to'g'ridan-to'g'ri
qo'ying (HTML'da `&#699;` = ʻ, `&#700;` = ʼ ham bo'ladi).

Kirill yozuvidagi reel kerak bo'lsa (foydalanuvchi so'rasa), template kirill shriftlarini ham
yuklaydi (ў қ ғ ҳ). Bitta reelda ikki yozuvni aralashtirmang.

## Raqam, sana, vaqt, pul

| Narsa | O'zbekcha | Izoh |
|---|---|---|
| Minglik | `12 500`, `1 200 000` | ingichka bo'shliq U+202F; `counter(..., suffix, true)` shuni qiladi. Yillar guruhlanmaydi: `2026` |
| Kasr | `2,3` | vergul, nuqta emas |
| Foiz | `34%` | bo'shliqsiz |
| Vaqt | `14:30` | 24 soatlik; AM/PM yo'q |
| Sana | `26-oktabr`, `26-oktabr, 2026` | oy nomi kichik harf bilan |
| Oylar | yanvar, fevral, mart, aprel, may, iyun, iyul, avgust, sentabr, oktabr, noyabr, dekabr | |
| Hafta kunlari | dushanba, seshanba, chorshanba, payshanba, juma, shanba, yakshanba | qisqasi: Du, Se, Ch, Pa, Ju, Sh, Ya |
| Davomiylik | `30 soniya`, `2,3 s`, `5 daqiqa`, `1 soat` | qisqartma: s, daq., soat |
| Pul | `12 500 soʻm`, `$19` | soʻm raqamdan keyin |
| Hajm | `39,3 MB`, `1,2 GB` | |
| Tartib son | `1-qadam`, `3-oʻrin` | defis bilan |

## iOS atamalari

| English | O'zbekcha |
|---|---|
| now | hozir |
| Today / Yesterday | Bugun / Kecha |
| OK | OK |
| Cancel | Bekor qilish |
| Done | Tayyor |
| Save / Saved | Saqlash / Saqlandi |
| Delete | Oʻchirish |
| Edit | Tahrirlash |
| Share | Ulashish |
| Copy / Copied | Nusxa olish / Nusxalandi |
| Send | Yuborish |
| Delivered / Read | Yetkazildi / Oʻqildi |
| Message | Xabar |
| Search | Qidiruv |
| Settings | Sozlamalar |
| Notifications | Bildirishnomalar |
| Allow / Don't Allow | Ruxsat berish / Ruxsat bermaslik |
| On / Off (holat) | Yoniq / Oʻchiq |
| Turn on / Turn off | Yoqish / Oʻchirish |
| Next / Back | Keyingi / Orqaga |
| Continue | Davom etish |
| Get (App Store tugmasi) | Olish |
| Install | Oʻrnatish |
| Open | Ochish |
| Upload / Uploading… | Yuklash / Yuklanmoqda… |
| Download | Yuklab olish |
| Loading… | Yuklanmoqda… |
| Editing… / Edited | Tahrirlanmoqda… / Tahrirlandi |
| Ready | Tayyor |
| Add a comment… | Izoh qoldiring… |
| Commented | Izoh qoldirildi |
| Type a message… | Xabar yozing… |
| Are you sure? | Ishonchingiz komilmi? |
| Error / Try again | Xatolik / Qayta urinish |
| Step 1 | 1-qadam |
| Followers | Obunachilar |
| Subscribe | Obuna boʻlish |
| Link in bio | Havola profilda |

## Uzunlik

O'zbekcha matn inglizchadan taxminan 20-40% uzunroq ("Settings" -> "Sozlamalar",
"Cancel" -> "Bekor qilish"). Shuning uchun:

- Tugma va pill'larda `white-space:nowrap` bilan sig'ishini snapshot'da tekshiring;
  sig'masa qisqaroq so'z tanlang (`Bekor qilish` o'rniga `Bekor`), shriftni kichraytirmang.
- Qator (`.row .lbl`) va bildirishnoma matni bir qatordan oshsa, ikki qatorga bo'ling yoki
  kartani balandroq qiling; matnni `…` bilan kesmang.
- Subtitrlar: bir qatorda ~24 harf (`options.json` da `"CAP_CHARS"`), 24 dan uzunlari
  avtomatik 54px ga tushadi. Juda uzun so'z bo'lsa `phrases.txt` da alohida qatorga qo'ying.

## Namuna reeldagi matnlar o'zbekchada

`examples/claude-reel/beats.html` dagi inglizcha matnlar o'zbekcha reelda shunday bo'ladi
(faqat namuna, har reelda gapirilgan so'zlarni ishlating):

| Namunada | O'zbekchada |
|---|---|
| Your full reel is edited. Ready to post. | Reelingiz toʻliq tahrirlandi. Joylashga tayyor. |
| Raw footage / Ready-to-post reel | Xom video / Joylashga tayyor reel |
| 32.3s · 13 long pauses | 32,3 s · 13 ta uzun pauza |
| The old way / Now | Eski usul / Hozir |
| Timeline / Hours of cutting | Taymlayn / Soatlab kesish |
| 3 steps / That's it. | 3 qadam / Tamom. |
| Install the skill / Upload raw footage / Mention the skill | Skillni oʻrnating / Xom videoni yuklang / Skillni eslating |
| Message Claude | Claudeʼga yozing |
| Claude is editing | Claude tahrirlamoqda |
| Cut every silence / Add captions / Motion graphics | Jimliklarni kesish / Subtitr qoʻshish / Motion grafika |
| ready to publish | joylashga tayyor |
| Make the captions bigger | Subtitrlarni kattaroq qil |
| Editing again… / Edited again | Qayta tahrirlanmoqda… / Qayta tahrirlandi |
| Add a comment… / Commented | Izoh qoldiring… / Izoh qoldirildi |
