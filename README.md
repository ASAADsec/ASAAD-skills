# ASAAD skills

Barcha shaxsiy skilllar bir joyda. Har bir papka bitta skill (`SKILL.md` ichida).

Bu repo `claude-sync/skills` dan avtomatik yangilanadi (`claude-sync/scripts/mirror-skills.ps1`):
yangi skill qo'shilsa, keyingi sinxronlashda shu yerga tushadi. Bu yerda qo'lda o'zgartirmang, ustidan yozib yuboriladi.

O'rnatish: kerakli papkani `~/.claude/skills/` ichiga ko'chiring.

`_plugins/<plagin>`: o'rnatilgan plaginlar skilllarining nusxasi (boshqa mualliflarniki).
Video, rasm, audio, shrift va 1 MB dan katta fayllar kirmaydi: to'liq versiyasi uchun plaginni o'rnating.

_project/<skill>: loyiha skilllari (amoCRM, MS Report, msolution.uz, Meta reklama). Server va mijoz ma'lumotlari yashirilgan. Sinxronlash bu papkaga tegmaydi.

Kirmaganlar:
- `gstack`: alohida repo, https://github.com/garrytan/gstack

`_library/<egasi>__<repo>`: GitHub'dagi top skill, plagin va modlar (14.12.2026, 226 manba repo, ~8.3 ming skill, ~1.5 ming plagin). Faqat ruxsat beruvchi litsenziyalar, har papkada asl LICENSE va SOURCE.md (manba, commit). Ro'yxat va holat: `_library/INDEX.md`. Hammasini bir yo'la o'rnatmang: kerakli bittasini `~/.claude/skills/` ga ko'chiring.
