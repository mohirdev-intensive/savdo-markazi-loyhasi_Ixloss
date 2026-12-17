# Ochiq savollar va kutilayotgan qarorlar

> Loyiha to'xtab qolmasligi uchun AI ba'zan biror narsani **taxmin qiladi**. Bu taxminlar yo'qolmasligi kerak:
> har biri shu yerga yoziladi, kim hal qilishi kerakligi bilan — **buyurtmachi** (stakeholder) yoki **dasturchi** (siz).
> Qaror qabul qilingach: holat `hal qilindi`, javob yoziladi va qaror `decisions.md` ga ko'chiriladi.

Buyurtmachiga savol berib bo'lmaydi (topshiriq qoidasi), shuning uchun "Hozircha taxmin" ustuni PRD dagi ASSUMPTION bilan mos bo'lishi shart.

| # | Savol | Kim hal qiladi | Hozircha nima taxmin qilindi | Nega muhim | Holat | Javob |
|---|---|---|---|---|---|---|
| 1 | Savdo markazida nechta qavat va nechta do'kon bor? | buyurtmachi | Demo uchun 3 qavat va taxminan 30 ta soxta do'kon | Xarita murakkabligi, qidiruv tezligi, kontent hajmi | ochiq | |
| 2 | Qavat rejalari (DWG/PDF) va do'konlar ro'yxati beriladimi? | buyurtmachi | Reja berilmagan: demo qavat sxemalarini o'zimiz chizamiz, do'kon ma'lumoti soxta va buni hujjatlarda aytamiz | Xaritaning aniqligi shu rejalarga bog'liq; asl reja bo'lmasa xarita faqat namuna | ochiq | |
| 3 | Rasmiy nom, domen, logo, brendbuk va haqiqiy suratlar bormi? | buyurtmachi | O'ylab topilgan nom, vaqtinchalik (placeholder) rasmlar | Dizayn va "premium" ko'rinish brendga bog'liq | ochiq | |
| 4 | Kontent uchun kim mas'ul va moderatsiya tartibi qanday? | buyurtmachi | MVP da bitta markaz xodimi barcha ma'lumotni admin panelda kiritadi, moderatsiya bosqichi yo'q | Eskirgan ma'lumot saytga ishonchni yo'qotadi; admin rollari shunga bog'liq | ochiq | |
| 5 | Byudjet chegarasi va ishga tushirish sanasi? | buyurtmachi | Byudjet yo'q: bepul yoki arzon hosting; muddat 1–2 hafta | Texnik tanlov va doira shunga bog'liq | ochiq | |
| 6 | Kelajakdagi onlayn sotuvda sotuvchi kim bo'ladi (markazmi, do'konmi)? | buyurtmachi | MVP da onlayn sotuv yo'q, bu savol keyinga qoladi | Marketplace modeli, to'lov va yuridik masalalarni belgilaydi | ochiq | |
| 7 | "To'lov moslashgan bo'lishi kerak": to'liq responsive dizaynmi yoki onlayn to'lov integratsiyasimi? | buyurtmachi (aniqlanmagan, dasturchi qaror qilmaydi) | Hozircha MVP da to'lov yo'q, responsive dizayn bor. Qaror qabul qilinmagan | Noto'g'ri talqin keraksiz to'lov tizimiga yoki yetishmagan funksiyaga olib keladi | ochiq | |
| 8 | "Mahsulot sotilishi ham aynan turetskiy": bu nimani anglatadi? | buyurtmachi | Aniqlanmagan. Kartochkada erkin matnli "mahsulot turlari" maydoni bo'ladi, boshqa narsa qurilmaydi | Do'kon ma'lumot maydonlari shunga bog'liq bo'lishi mumkin | ochiq | |
| 9 | Bot yoki kabinet orqali do'kon egasi kiritgan narx, mahsulot va aksiya nashrdan oldin admin tasdig'idan o'tadimi? | buyurtmachi | 2-bosqichga qoldirildi. Taxmin: tasdiqlanmagan ma'lumot omma uchun ko'rinmaydi | Tasdiqlash jarayoni bot va rollarni loyihalashga ta'sir qiladi | ochiq | |
| 10 | Ustuvorlik №2 (do'konlar o'zi yangilashi) MVP da bajarilmaydi, bu ma'qulmi? | dasturchi | MVP da ma'lumotni faqat markaz administratori kiritadi, do'kon egalari uchun bot 2-bosqichda | Ikkinchi ustuvorlik birinchi versiyada ko'rinmaydi, buni oldindan bilish kerak | hal qilindi | 2026-12-17, dasturchi: hozircha qabul qilindi. MVP da barcha do'konlar va ma'lumotlarni administrator admin panel orqali boshqaradi; mustaqil boshqaruv 2-bosqichda. Vaqtinchalik MVP qarori va ASSUMPTION sifatida qoladi |
| 11 | Aksiyalar bo'limi va foto/video MVP ga kiradimi? | dasturchi | Do'kon rasmlari va aksiyalar (oddiy ro'yxat) MVP da; professional video 2-bosqichda. Bosh sahifadagi markaz rasmi: ASSUMPTION (demo rasm, Should) | 3-ustuvorlikning asosiy qismi shu; TZ aksiyalarni MVP ga kiritgan | hal qilindi | 2026-12-17, dasturchi: do'kon rasmlari MVP da bo'lsin; aksiyalar oddiy ro'yxat ko'rinishida MVP ga kirsin; professional videolar keyingi bosqichga |
| 12 | MVP qaysi tillarda bo'ladi? | dasturchi | Faqat o'zbek (lotin). Rus va ingliz tillari keyinroq; kirill harflari bilan qidiruv MVP da yo'q (ASSUMPTION). TZ o'zbek va rus tillarini so'ragan | Matnlar, qidiruv va xarajat soni ikki baravar o'zgaradi | hal qilindi | 2026-12-17, dasturchi: MVP faqat o'zbek tilida (lotin). Kelajakda rus va ingliz tillarini qo'shishga tayyor arxitektura ko'zda tutilsin |
| 13 | Xaridor uchun akkaunt yoki ro'yxatdan o'tish kerakmi? | buyurtmachi | Kerak emas, xaridor shaxsiy ma'lumot kiritmaydi | Shaxsiy ma'lumot qonunchiligi va murakkablik | ochiq | |
| 14 | Xaritada do'kon qanday belgilanadi: qizil nuqtami yoki zona rangimi? Referens sayt qaysi? | dasturchi | Zona rang bilan ajratiladi va markazida nuqta bo'ladi (ikkala ovozli xabar va TZ ni birlashtiradi). Referens sayt noma'lum | Xarita asosiy funksiya (ustuvorlik №1), dizaynga ta'sir qiladi | ochiq | |
