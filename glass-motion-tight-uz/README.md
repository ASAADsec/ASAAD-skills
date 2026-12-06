# Apple Motion

Xeronza reellari uchun iOS glass uslubi: oq sahifa, haqiqiy iOS komponentlari, prujinali
animatsiyalar, spiker kartasi layoutlari (A/B/C/D) va o'zbekcha subtitrlar. Asosi:
`glass-motion-tight` skillining o'zbekchaga moslangan versiyasi (`glass-motion-tight-uz`).

| Fayl / papka | Ichida nima bor |
|---|---|
| `QOIDALAR.md` | Foydalanuvchi bergan barcha qoidalar va ish tartibi (har ishdan oldin o'qiladi) |
| `GOYALAR.md` | G'oyalar va tuzatishlar jurnali, sana bilan (eng yangisi tepada) |
| `skill\` | To'liq skill: `SKILL.md` (batafsil qo'llanma), `scripts\`, `assets\` (dvigatel, CSS, shablon, tovushlar), `references\` (iOS komponentlari, o'zbekcha UI matnlari), `examples\` |
| `glass-motion-tight-uz.zip` | Skillning Claude'ga yuklash uchun arxivi |
| `model\yunet.onnx` | Yuzni topish modeli (yuz hech qachon to'silmaydi) |
| `namunalar\test\` | test.mp4 reeli (20 s): beats, phrases, plan, sfx, ssenariy |
| `namunalar\PR1\` | PR1.mp4 reeli (36 s, v2): beats, phrases, plan, sfx, ssenariy, options, kadr namunalari |
| `namunalar\1124-token-skills\` | 1123 shablonining ikkinchi qo'llanishi (30 s, 3 skill, oxirida akkauntlar) |
| `namunalar\1123-skills\` | Faqat ovozdan to'liq ekran animatsiya (47 s): videosiz rejim, haqiqiy ilova ikonkalari, `at()` so'z yordamchisi |

Claude har yangi Apple Motion ishidan oldin shu papkani o'qiydi va har bir yangi qoida yoki
g'oyani shu yerga (`GOYALAR.md`, doimiy bo'lsa `QOIDALAR.md` ga ham) yozib boradi.
