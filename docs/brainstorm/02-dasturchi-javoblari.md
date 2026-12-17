# 02 — Dasturchi javoblari: ustuvorliklar va MVP chegarasi

Sana: 2026-12-17 · Faza 1 · Savollar: `01-materiallar-tahlili.md`, 6-bo'lim

Bu yozuvdagi qarorlar **dasturchining** dastlabki qarorlari (buyurtmachi tasdig'i yo'q: unga savol berib bo'lmaydi).
PRD da ular **CONFIRMED** (dasturchi tasdiqlagan), **ASSUMPTION** (taxmin) yoki **OPEN QUESTION** deb belgilanadi.

## Javoblar

1. **Ustuvorlik tartibi.**
   1. Xaridor kerakli do'konni interaktiv xarita va qidiruv orqali tez topadi.
   2. Do'kon egalari o'z ma'lumot va mahsulotlarini mustaqil yangilaydi.
   3. Zamonaviy premium dizayn, foto, video va aksiyalar markaz obro'sini oshiradi.
2. **MVP (1–2 hafta):** bosh sahifa, do'konlar katalogi va kategoriyalar, qidiruv, qavatlar bo'yicha interaktiv xarita, do'kon haqida batafsil ma'lumot, minimal admin panel (do'konlar va joylashuvlar), responsive dizayn.
   MVP dan tashqarida: Telegram bot, alohida ijarachi kabineti, analitika, 2FA, marketplace, onlayn to'lov.
3. **Telegram bot** birinchi navbatda **do'kon egalari** uchun (mahsulot qo'shish, rasm, narx, aksiya e'lon qilish). Xaridorlarga hozircha saytdagi telefon va Telegram havolalari yetarli.
4. **"To'lov moslashgan"** va **"turetskiy"**: qaror qilinmaydi, `OPEN_QUESTIONS.md` ga yoziladi.
5. **Marketplace** MVP da yo'q. Do'kon kartochkasida: asosiy ma'lumot, qavat, xaritadagi joy, aloqa. Mahsulot katalogi keyingi bosqichda; keyinroq kartochkada 3–5 mahsulot ko'rsatish ko'rib chiqiladi.

## Brainstorm paytida topilgan taranglik (dasturchi bilan muhokama kerak)

- **Ustuvorlik №2 va MVP mos kelmaydi.** Do'konlarning mustaqil yangilashi ikkinchi o'rinda, lekin uning ikkala yo'li (bot, ijarachi kabineti) MVP dan chiqarilgan. MVP da ma'lumotni faqat markaz xodimi admin panel orqali kiritadi. Ya'ni ustuvorlik №2 MVP da **bajarilmaydi**, 2-bosqichga qoladi. PRD da ASSUMPTION sifatida yozildi.
- **Aksiyalar, foto va video MVP ro'yxatida yo'q**, lekin 3-ustuvorlikka kiradi. TZ aksiyalarni MVP ga kiritgan. PRD da "Should" deb qo'yildi, dasturchi tasdiqlashi kerak.
- **Tillar** haqida javob yo'q (TZ: o'zbek va rus). PRD da OPEN QUESTION.
- **Admin panel 2FA siz.** Shuning uchun admin kirishi kamida parol va rate limit bilan himoyalanishi kerak (Faza 3 da ko'riladi).

## Tarangliklar bo'yicha qarorlar (2026-12-17, 15:28)

- **OQ 10.** Ustuvorlik №2 MVP da bajarilmasligi hozircha qabul qilindi. MVP da barcha do'konlar va ma'lumotlarni markaz administratori admin panel orqali boshqaradi; do'kon egalarining mustaqil boshqaruvi 2-bosqichga qoladi. Hujjatlarda vaqtinchalik MVP qarori va ASSUMPTION deb yozilgan.
- **OQ 11.** Do'kon rasmlari MVP da bo'lishi kerak. Aksiyalar oddiy ro'yxat ko'rinishida MVP ga kiradi. Professional videolar keyingi bosqichga.
- **OQ 12.** MVP faqat o'zbek tilida (lotin). Kelajakda rus va ingliz tillarini qo'shishga tayyor arxitektura ko'zda tutiladi.
- Buyurtmachi tasdig'i kerak bo'lgan qolgan savollar OPEN QUESTION bo'lib qoladi. Demo ma'lumotlar haqiqiy ma'lumotdan alohida belgilanadi.
- Natijada admin panelga ikki ish qo'shildi (rasm yuklash, aksiyalar boshqaruvi): MVP hajmi biroz oshdi, PRD xavf jadvalida yozilgan.

## Natija

- `docs/OPEN_QUESTIONS.md`: 14 ta savol, shundan 3 tasi (10, 11, 12) hal qilingan, 11 tasi ochiq.
- `docs/PRD.md`: v0.1 (texnik stack yo'q).
- `docs/decisions.md`: 6 ta yozuv.
