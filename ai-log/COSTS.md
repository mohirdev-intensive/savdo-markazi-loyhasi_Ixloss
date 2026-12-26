# Xarajatlar (Costs)

> Har sessiya oxirida AI bitta qator qo'shadi. Oxirida loyiha qancha vaqt va pulga tushganini bilasiz:
> buyurtmachi ham, ish beruvchi ham aynan shuni so'raydi.
> Tokenlar va narx vositadan olinadi (Claude Code: `/cost` yoki `/usage`, Codex: `/status`, Gemini CLI: `/stats`).
> Noma'lum bo'lsa `unknown` yoziladi, hech qachon o'ylab topilmaydi.

## Byudjet qoidasi (dasturchi belgilagan, 2026-12-17)

- Butun loyiha uchun AI va boshqa vositalar xarajati **jami $5.00 dan oshmasligi kerak**.
- Pullik API, servis yoki obuna **dasturchining ruxsatisiz ishlatilmaydi**. Har bir pullik variant avval narxi bilan taklif qilinadi va ruxsat so'raladi.
- Keyingi fazalarda (research, planning, deploy) bepul yoki limit ichidagi variantlar tanlanadi; pullik narsa (hosting, domen, tashqi API) bo'lsa, narxi `docs/RESEARCH.md` va `docs/decisions.md` da yoziladi.
- Aniq xarajat noma'lum bo'lsa `Unknown` yoziladi. Taxminiy summa haqiqiy xarajat sifatida yozilmaydi.

## Hisob holati (2026-12-17, sessiya oxiri)

| Ko'rsatkich | Qiymat |
|---|---|
| Byudjet limiti | $5.00 |
| Aniq ma'lum xarajat | $0.00 (hech qanday pullik API, hosting, domen yoki obuna ulanmagan va ishlatilmagan) |
| Noma'lum xarajat | Claude sessiyasining tokenlari va narxi (bu muhitda ko'rinmadi) |
| Qolgan byudjet | Aniq hisoblab bo'lmaydi: $5.00 − noma'lum AI xarajati. Ma'lum xarajat bo'yicha: $5.00 gacha |
| Hisob holati | Qisman: faqat vaqt aniq qayd etilgan, tokenlar va narx Unknown |

## Sessiyalar

| Sana | Vosita / model | Faza | Vaqt (soat) | Tokenlar (in / out) | Narx ($) | Izoh |
|---|---|---|---|---|---|---|
| 2026-12-17 | Claude (Claude Code muhiti, model Sonnet 5.5) | 1 (Brainstorm) | 1.17 (14:45–15:55, sessiya jurnali bo'yicha) | Unknown / Unknown | Unknown | Tokenlar va narx bu muhitda ko'rinmadi. Claude Code da `/cost` yoki `/usage` natijasini yuboring, shunda to'ldiriladi. Kod yozilmadi, tashqi pullik servis ishlatilmadi |
| 2026-12-20 | Claude (Claude Code muhiti, model Sonnet 5.5) | 2 (Research, Sessiya A: T1) | 17:05–18:11 (sessiya jurnali bo'yicha, taxminan 1.1 soat) | Unknown / Unknown | Unknown | Dasturchi ma'lumotiga ko'ra limitning taxminan 4% ishlatilgan (18:11 holatida; bu dollar emas, aniq narx emas). Tashqi pullik servis ishlatilmadi. Taxminan 9 sahifa o'qildi, 5 qidiruv |
| 2026-12-20 | Claude (Claude Code muhiti, model Sonnet 5.5) | 2 (Research T2–T5, bo'limlar 6–8, PRD 0.2) | 18:11–19:06 (taxminan 0.92 soat) | Unknown / Unknown | Unknown | Pullik servis ishlatilmadi. Taxminiy sanash: shu qismda taxminan 41 qidiruv va 11 sahifa o'qildi (aniq hisob yuritilmagan). `/cost` yuborilmagan |
| 2026-12-23 | Claude (Claude Code muhiti, model Sonnet 5.5) | 3 (Planning) | 13:46–15:51 (sessiya jurnali bo'yicha, taxminan 2.08 soat; 15:51 dan keyingi hujjat yozish vaqti hali hisoblanmagan) | Unknown / Unknown | Unknown | Pullik servis ishlatilmadi. Tokenlar va narx bu muhitda ko'rinmadi: `/cost` natijasini yuboring. |
| 2026-12-23 | Claude (Claude Code muhiti, model Sonnet 5.5) | 3 (Planning, tugadi) → 4 (Build, Stage 1: 0.1.0 qisman) | 15:51–21:55 (sessiya jurnali bo'yicha taxminan 6.07 soat; shundan taxminan 3.5 soat 16:35 dan 20:02 gacha tanaffus bo'lgan, faol ish vaqti emas) | Unknown / Unknown | Unknown | Pullik servis ishlatilmadi (Neon va Render akkauntlari hali yaratilmagan). Sessiya 22:53 da to'xtatildi. Tokenlar va narx bu muhitda ko'rinmadi: `/cost` natijasini yuboring |
| 2026-12-25 | Claude (Claude Code muhiti, model Sonnet 5.5) | 4 (Build: Stage 1 deploy, Stage 2 boshi) → 5 (Ship, qisman) | 13:52–22:50 (sessiya jurnali bo'yicha taxminan 8.97 soat; 16:07–19:43 oralig'ida ~3.6 soat tanaffus bor, faol vaqt taxminan 5.4 soat) | Unknown / Unknown | Unknown | Render Free va Neon Free ishlatildi, pullik reja tanlanmagan (dasturchi: Render karta so'ramadi). Tokenlar va narx bu muhitda ko'rinmadi; dasturchi /cost yuborsa to'ldiriladi |
| 2026-12-26 | Claude (Claude Code muhiti, model Sonnet 5.5) | 4 (Build: Stage 2–4, dizayn, 0.2.0–0.4.0 relizlari) | 12:40–20:49 (xabarlar vaqti bo'yicha, taxminan 8 soat; tanaffuslar hisoblanmagan) | Unknown / Unknown | Unknown | Pullik servis ishlatilmadi. Dasturchi 2026-12-26 20:49: `/cost` da hech narsa ko'rinmadi, shuning uchun tokenlar va narx Unknown qoladi |

**Jami:** taxminan 28.3 soat (1.17 + 1.1 + 0.92 + 2.08 + 6.07 + 8.97 + 8.0; 2026-12-23 qatorida ~3.5 soat va 2026-12-25 qatorida ~3.6 soat tanaffus bor, shuning uchun faol ish vaqti kamroq) · tokenlar: Unknown · narx: Unknown (aniq ma'lum xarajat: $0.00 · byudjet limiti: $5.00 · dasturchi xabari: limitning ~4% ishlatilgan, 2026-12-20 18:11; keyingi o'lchov yo'q)
