# Rivojlanish bosqichlari (Stages)

> Versiya 0.1 · 2026-12-23 · **CONFIRMED:** 4 bosqich (variant C), dasturchi tasdiqlagan. Har bosqich oxirida: VERSION + CHANGELOG + `docs_check.py` + git tag.
> Vaqt baholari mening taxminim (FIKR), o'lchanmagan. Dasturchining tezligi va deploy qancha vaqt olishi noma'lum.

## Kalendar (CONFIRMED, dasturchi 2026-12-23)

| Kun | Ish vaqti | Reja |
|---|---|---|
| 23-dek (bugun) | 5 soat | Faza 3 hujjatlari, Stage 1 (0.1.0). Vaqt qolsa: xarita prototipi |
| 24-dek | yo'q | — |
| 25-dek | 8–9 soat | Stage 2 (0.2.0), Stage 3 (0.3.0) |
| 26-dek | 8–9 soat | Stage 4 (0.4.0), topshirish |
| 27-dek | yo'q | Rasmiy muddat; topshirish 26-dekabrda |

Jami 21–23 soat. Dasturchi aytgan "50 soat" 25–26-dekabr kunlariga tegishli ekan va kunlik 8–9 soatga mos kelmaydi; reja kunlik soatlarga qurilgan.

**Nazorat nuqtasi:** 25-dekabr kechasi holatni birga ko'ramiz. Orqada qolsak, kesish tartibi: F9 → F4b → F5b. Must elementlarini faqat dasturchi tasdiqlasa kesamiz.

## Stage 1 — Asos, admin va deploy · 0.1.0 (23-dek, ~4–5 soat, FIKR)

**Maqsad:** ishlaydigan Django ilova Render da jonli havolada; admin orqali demo do'konlar boshqariladi. Keyingi hamma narsa shu asosda quriladi.

**Vazifalar:**
- [x] Django loyiha asosi, `.env.example`, Neon ulanishi muhit o'zgaruvchisi orqali
- [x] Modellar va migratsiyalar (FLOOR, ZONE, STORE, CATEGORY, PROMOTION; N:M bog'lanish)
- [x] Admin: ikki rol (bosh admin, kontent admin) guruhlar orqali; `is_demo` adminda ko'rinadi
- [x] Demo-ma'lumot skripti (3 qavat, taxminan 30 soxta do'kon, zonalar; hammasi demo deb belgilanadi, F11, OQ 1–2)
- [x] Login urinishlarini cheklash (kutubxona tanlanadi va sababi yoziladi, OQ 31)
- [x] `GET /health` (200 va versiya)
- [x] Render va Neon akkauntlari; deploy; Render karta talabini tekshirish (OQ 32)
- [x] `docs/DEPLOY.md` birinchi versiyasi (rollback: oxirgi 2 deploy gacha)
- [x] Testlar: modellar va qoidalar (N:M, zona qoidasi), `/health`, ruxsatlar (kontent admin cheklovi)

**Tayyor deb hisoblanadi (Definition of Done):**
- [ ] Jonli havolada `/health` 200 va versiyani qaytaradi
- [ ] Admin orqali do'kon qo'shish va zonaga bog'lash ishlaydi
- [x] Testlar o'tadi
- [ ] VERSION = 0.1.0, CHANGELOG yozildi, `git tag -a v0.1.0`

**Agar vaqt qolsa (shartli):** xarita prototipi: bitta qavat SVG, bosiladigan zona va ma'lumot oynasi (OQ 25). Qolmasa, 25-dekabrga o'tadi.

## Stage 2 — Katalog, do'kon kartochkasi va qidiruv · 0.2.0 (25-dek ertalab, ~4–5 soat, FIKR)

**Maqsad:** xaridor do'konni nom yoki kategoriya bo'yicha topadi va kartochkasini ko'radi.

**Vazifalar:**
- [x] Bosh sahifa (F1), katalog va kategoriya filtri (F2)
- [x] Qidiruv: `o'`, `g'` apostrof variantlarini normallashtirish (F3)
- [x] Do'kon kartochkasi: o'z URL i, `tel:` va `t.me` havolalari, qavat zonalardan (F5)
- [x] Rasm yuklash (admin) va ko'rsatish bazadan: tur va hajm tekshiruvi (F6, F5)
- [x] Faqat o'qiydigan JSON yo'llari (qidiruv) va so'rovlarni cheklash
- [x] Matnlar bitta joyda (F10): mexanizm shu bosqichda tanlanadi va tushuntiriladi
- [x] Demo belgisi va saytdagi demo ogohlantirishi (F11)
- [x] Bo'sh, yuklanish va xato holatlari
- [x] Responsive asos (360 px)
- [x] Testlar: normallashtirish, qidiruv, rasm tekshiruvi

**Tayyor deb hisoblanadi:**
- [x] Bosh sahifadan do'kon kartochkasiga 3 bosishda yetiladi (brauzerda tekshirildi: 2 bosish)
- [x] "o'" va "oʻ" bilan qidiruv bir xil natija beradi (test)
- [ ] Jonli havolada ishlaydi, `/health` versiyani ko'rsatadi
- [ ] VERSION = 0.2.0, CHANGELOG, `git tag -a v0.2.0`

## Stage 3 — Xarita · 0.3.0 (25-dek kunduzi va 26-dek ertalab, ~3–4 soat, FIKR)

**Maqsad:** qavat tanlanadi, do'kon zonasi xaritada belgilanadi va bosilsa ma'lumot oynasi chiqadi.

**Vazifalar:**
- [x] Demo qavat rejalari SVG (3 qavat, o'zimiz chizamiz, OQ 1–2)
- [x] Xarita sahifasi: qavat tanlagich, bosiladigan zonalar, tanlanganni rang va nuqta bilan ajratish (F4)
- [x] Qidiruv natijasidan xaritaga o'tish
- [x] Telefonda sinash (OQ 25) va zona hajmi muammosi bo'lsa ro'yxat zaxirasi (faqat Chrome emulyatsiyasida, 360 px, sensorli bosish; HAQIQIY telefonda hali sinalmagan; ro'yxat zaxirasi qilindi)
- [x] Testlar: zona—do'kon bog'lanishi, xaritada noto'g'ri do'kon belgilanmasligi

**Tayyor deb hisoblanadi:**
- [x] Qidiruv, filtr va xarita bir xil do'konni ko'rsatadi (test)
- [x] 360 px ekranda zona bosiladi (emulyatsiya: eng kichik zona 46×62 px)
- [ ] VERSION = 0.3.0, CHANGELOG, `git tag -a v0.3.0`

## Stage 4 — Aksiyalar, sayqal va topshirish · 0.4.0 (26-dek, ~6–7 soat, FIKR)

**Maqsad:** MVP to'liq, xavfsizligi tekshirilgan, hujjatlari tayyor va topshirilgan.

**Vazifalar:**
- [x] Aksiyalar ro'yxati, muddati o'tgani yashiriladi; admin boshqaruvi (F8, F6)
- [x] Mobil Lighthouse o'lchash: lokal serverda 98–100 (maqsad ≥ 80); jonli saytda o'lchanmagan; haqiqiy telefonda sayqal HALI QILINMAGAN
- Kesildi (2026-12-26, dasturchi tasdiqladi): F9 (bosh sahifa rasmi), F4b (siljitish va kattalashtirish), F5b (galereya). Keyinroq qo'shish yo'li: docs/decisions.md
- [ ] Auth va ommaviy yo'llarni boshqa sessiyada yoki boshqa vositada tekshirish; topilganini yozish (o'z tekshiruvim bajarildi va ARCHITECTURE 5.1 da yozildi; mustaqil sharh hali yo'q)
- [ ] Uyg'onish vaqtini o'lchash va README da yozish
- [x] README (shablon bo'yicha) va skrinshotlar `docs/readme/` (0.3.0 holatiga yangilandi, yakuniy yangilash topshirishdan oldin)
- [ ] Bazaning qo'lda eksporti (topshirishdan oldin bekap)
- [ ] `PORTFOLIO.md` (dasturchi o'z so'zi bilan), `ai-log/PROGRESS.md` (`osish`), `COSTS.md`
- [ ] `docs_check.py` → OK, repoda parol va `.env` yo'q, repo public
- [ ] Topshirish formasi (SUBMISSION.md)

**Tayyor deb hisoblanadi:**
- [ ] SUBMISSION.md dagi hamma band belgilangan
- [ ] Jonli sayt ishlaydi, `/health` versiyani ko'rsatadi
- [ ] VERSION = 0.4.0 (bajarildi 2026-12-26), CHANGELOG (bajarildi), `git tag -a v0.4.0`, topshirish formasi yuborilgan
