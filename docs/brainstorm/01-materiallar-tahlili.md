# 01 — Buyurtmachi materiallari tahlili

Sana: 2026-12-17 · Faza 1 · Manba: `projects/mall-portal/inputs/` (3 ovozli xabar, TZ_UZ_RU.md)

## 1. Buyurtmachi nima istaydi (o'z so'zlarimiz bilan)

Savdo markazi o'zining "raqamli vitrinasi"ni xohlaydi. Asosiy fikr: kelgan odam
kerakli do'konni tez topsin (kategoriya yoki nom bo'yicha) va xaritada qaysi qavat
va qayerda ekanini ko'rsin. Ikkinchi fikr: sayt savdo markazining darajasini
ko'rsatsin: zamonaviy, minimalistik, "premium" ko'rinish, haqiqiy foto va dron
videosi bilan odamlarni kelishga undasin. Uchinchi fikr: markaz o'zi aksiyalar
va yangiliklarni joylab tursin, do'konlar esa (Telegram bot yoki kabinet orqali)
o'z mahsulot va narxlarini yangilab tursin. Kelajakda onlayn marketplace
bo'lishi mumkin, lekin hozir shart emas.

## 2. Ovozli xabarlar va TZ ning farqi

Ovozli xabarlar qisqa va g'oyaviy (~3,5 daqiqa). TZ esa ancha katta: admin panel,
4 ta rol, 2FA, audit jurnali, analitika, CSV/Excel import, 99,5% uptime,
Lighthouse ≥ 80, 2 til, 2–3 bosqich. TZ ni kimdir (ehtimol AI yoki konsultant)
ovozli xabarlar asosida kengaytirgan. Savol: TZ dagi qaysi qism buyurtmachining
haqiqiy istagi, qaysi biri "bo'rttirilgan"?

## 3. Noaniq joylar (transkripsiya xatolari)

| Matnda | Mumkin talqin | Ishonch |
|---|---|---|
| "to'lov moslashgan bo'lishi kerak" | "to'liq moslashgan" (responsive) bo'lishi kerak. Oldingi gap telefon/planshet/kompyuter haqida, to'lov haqida gap yo'q | yuqori |
| "ish taqasini ochish" | "ishtahasini ochish": odamlarda kelishga qiziqish uyg'otish | o'rta |
| "mahsulot sotilishi ham aynan turetskiy" | Do'konda qanday mahsulot (ehtimol turk brendlari) sotilishini ko'rsatish; yoki "aynan" + "turi". Aniq emas | past |
| "o'zimiz anavi joylashtirib turishsa bo'ladigan" | Markaz xodimlari yangiliklar/aksiyalarni o'zi joylay olsin (admin panel) | o'rta |
| 1-xabar oxiri "...o'ziga yoqqani tanlab," | Gap qirqilgan: xaridor do'kon mahsulotlarini ko'rib tanlaydi (marketplace). Davomi yo'q | — |
| "xuddi [boshqa savdo markazi] saytiga o'xshab" | Referens sayt noma'lum (nom olib tashlangan). Qanday xarita ekanini bilmaymiz | — |

## 4. Qarama-qarshi yoki taranglik joylari

1. **Marketplace**: 1-xabarda "kelajakda" deydi; TZ MVP ga kiritmaydi; lekin 2-xabarda do'konlar mahsulot va narxini o'zi joylaydi. Mahsulot katalogi qayergacha MVP?
2. **Telegram bot kim uchun?** 2-xabarda "do'konlar uchun alohida bot" (do'konlar mahsulot joylaydi). TZ MVP jadvalida bot xaridor uchun (qidiruv, aksiya, xarita). Ikkalasi ham TZ 4-bo'limda bor. Bitta bot yoki ikkita?
3. **Premium ko'rinish va tezlik**: dron video, ko'p foto va Lighthouse mobile ≥ 80, Toshkent mobil interneti. Bular bir-biriga zid bo'lishi mumkin.
4. **Muddat**: TZ pudratchiga 8–13 hafta beradi; bu topshiriqda 1–2 hafta. MVP ni keskin kesish kerak.
5. **Qizil nuqta va SVG zona**: 1-xabarda "qizil nuqta bo'lib" belgilanadi; TZ da "zona rang bilan ajratiladi". Mayda farq, lekin dizaynga ta'sir qiladi.
6. **Ro'yxatdan o'tish**: TZ ruscha qismi xaridordan majburiy registratsiya so'ramaydi; o'zbekcha qismida telefon/Telegram ID "faqat zarurat bo'lsa" yig'iladi. Xaridor akkaunti kerakmi?

## 5. Berilmagan ma'lumotlar (faqat buyurtmachi hal qiladi)

TZ III bo'limi: qavatlar va do'konlar soni; qavat rejalari va do'konlar ro'yxati;
domen, logo, brendbook, suratlar; kontent uchun mas'ul va moderatsiya tartibi;
byudjet va ishga tushirish sanasi; kelajakdagi onlayn sotuvda sotuvchi kim.
Qo'shimcha o'zimiz topgan: kimga qanday huquq (kim tasdiqlaydi), til (lotin/kirill
qidiruv) va ish vaqti ma'lumotlari. Ular `docs/OPEN_QUESTIONS.md` ga dasturchi
bilan muhokamadan keyin yoziladi.

## 6. Dasturchiga berilgan savollar

(Javoblar keyingi brainstorm yozuvida: `02-...md`.)

1. Sizningcha saytning №1 maqsadi nima: do'konni tez topish, markaz obro'sini ko'rsatish yoki do'konlar o'zi ma'lumot yangilashi?
2. 1–2 haftada nima MVP ga kiradi? TZ dagi qaysi modullarni birinchi bo'lib olib tashlaysiz?
3. Telegram bot: xaridor uchunmi, do'konlar uchunmi, ikkalasi uchunmi?
4. "To'lov moslashgan" va "turetskiy" so'zlarini qanday talqin qilasiz?
5. Marketplace va mahsulot katalogi: butunlay doiradan tashqarimi yoki "do'kon kartochkasida 3–5 mahsulot" kabi yengil variantmi?
