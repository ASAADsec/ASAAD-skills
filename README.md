# ASAAD skills

Barcha shaxsiy skilllar bir joyda. Har bir papka bitta skill (`SKILL.md` ichida).

Bu repo `claude-sync/skills` dan avtomatik yangilanadi (`claude-sync/scripts/mirror-skills.ps1`):
yangi skill qo'shilsa, keyingi sinxronlashda shu yerga tushadi. Bu yerda qo'lda o'zgartirmang, ustidan yozib yuboriladi.

O'rnatish: kerakli papkani `~/.claude/skills/` ichiga ko'chiring.

`_plugins/<plagin>`: o'rnatilgan plaginlar skilllarining nusxasi (boshqa mualliflarniki).
Video, rasm, audio, shrift va 1 MB dan katta fayllar kirmaydi: to'liq versiyasi uchun plaginni o'rnating.

_project/<skill>: loyiha skilllari (amoCRM, MS Report, msolution.uz, Meta reklama). Server va mijoz ma'lumotlari yashirilgan. Sinxronlash bu papkaga tegmaydi.

2026-12-12: ochiq repolardan 4 979 ta skill qo'shildi (MIT / Apache-2.0). Manba va litsenziyalar: [THIRD_PARTY.md](THIRD_PARTY.md).
Litsenziyasi tarqatishga ruxsat bermaydigan 21 tasi `.gitignore` da.

Kirmaganlar:
- `gstack`: alohida repo, https://github.com/garrytan/gstack
