# PRD — Product Requirements Document

> Faza 1 da birinchi versiya (nima va nega), Faza 3 da batafsil versiya.
> Stakeholder hal qilishi kerak bo'lgan savollar → `OPEN_QUESTIONS.md`. Taxminlar **ASSUMPTION** deb belgilanadi.

- **Versiya:** 0.1 · **Sana:** 2026-12-17 · **Holat:** draft

**Belgilar.** **CONFIRMED**: dasturchi 2026-12-17 da tasdiqlagan qaror (`docs/brainstorm/02-dasturchi-javoblari.md`, `docs/decisions.md`); buyurtmachi tasdig'i yo'q, chunki unga savol berib bo'lmaydi.
**ASSUMPTION**: materiallarda javob yo'q yoki qaror vaqtinchalik, taxmin qilindi. **OPEN QUESTION (OQ n)**: hal qilinmagan, `OPEN_QUESTIONS.md` dagi n-qator.
Demo ma'lumotlar (nom, do'konlar, qavat sxemalari, rasmlar) o'ylab topilgan: ular haqiqiy ma'lumotdan alohida belgilanadi (F11) va hujjatlarda ham shunday e'lon qilinadi.

## 1. Muammo
Savdo markazi tashrif buyuruvchilari kerakli do'konni tez topa olishlari va markazning darajasini ko'rishlari uchun yagona onlayn joy kerak (ovozli xabar 1). Hozir buni qanday hal qilishlari materiallarda aytilmagan.
- ASSUMPTION: hozir do'konni topish uchun odam binoda yo'l qidiradi yoki xodimdan so'raydi; yagona raqamli manba yo'q. Buni tekshirib bo'lmaydi (OQ 1–3 ga qarang).
- Do'kon ma'lumotlarini (mahsulot, narx, aksiya) yangilab turish kerak, aks holda sayt eskiradi (ovozli xabar 2).

## 2. Maqsad va muvaffaqiyat mezonlari
Maqsadlar ustuvorlik tartibida (CONFIRMED):
1. Xaridor kerakli do'konni interaktiv xarita va qidiruv orqali tez topadi.
2. Do'kon egalari o'z ma'lumot va mahsulotlarini mustaqil yangilaydi. Bu MVP da bajarilmaydi: dasturchi 2026-12-17 da buni vaqtinchalik MVP qarori sifatida qabul qildi, mustaqil boshqaruv 2-bosqichga qoladi (ASSUMPTION; OQ 10 hal qilindi).
3. Zamonaviy premium dizayn, foto, video va aksiyalar markaz obro'sini oshiradi. MVP da: do'kon rasmlari va aksiyalar ro'yxati; professional video 2-bosqichda.

MVP uchun muvaffaqiyat mezonlari (ASSUMPTION: analitika MVP da yo'q, shuning uchun qo'lda tekshiriladi):
- Bosh sahifadan istalgan do'kon kartochkasiga 3 bosishda yetib borish (TZ qabul mezoni: "2–3 bosish").
- Qidiruv, kategoriya filtri va xarita bir xil do'konni ko'rsatadi; xaritada noto'g'ri do'kon belgilanmaydi.
- Telefonda (360 px dan boshlab) hamma narsa ishlaydi va bosiladi.
- Muddati o'tgan aksiya ro'yxatda ko'rinmaydi.
- Mobil Lighthouse Performance ≥ 80 (TZ maqsadi; ASSUMPTION: shuni maqsad qilib olamiz).

Keyingi bosqich KPI lari (TZ dan, MVP da o'lchanmaydi): qidiruv → kartochka ochish, kartochka → aloqa bosish.

## 3. Foydalanuvchilar (personas)
| Rol | Kim | Asosiy ehtiyoj |
|---|---|---|
| Xaridor | Savdo markaziga kelgan yoki kelmoqchi bo'lgan odam, ko'pincha telefonda (CONFIRMED) | Kerakli do'konni (nom yoki kategoriya bo'yicha) tez topish, qaysi qavat va qayerda ekanini ko'rish, aksiyalarni ko'rish, do'kon bilan bog'lanish |
| Markaz administratori | Markaz marketingi yoki ma'muriyati xodimi. MVP da barcha do'kon va aksiya ma'lumotini faqat shu xodim boshqaradi (CONFIRMED, vaqtinchalik); nechta xodim bo'lishi ASSUMPTION | Do'konlar, ularning xaritadagi joyi, rasmlari va aksiyalarni kiritish va yangilash |
| Do'kon egasi | Ijarachi (2-bosqich) | Mahsulot, narx va aksiyani o'zi yangilash (bot orqali, CONFIRMED yo'nalish) |
| Markaz rahbariyati | Buyurtmachi | Markaz yaxshi ko'rinishi; saytga ishonch |

## 4. Asosiy foydalanish ssenariylari (user stories)
- Men xaridor sifatida do'kon nomini yozib, uning qaysi qavatda va xaritada qayerda ekanini ko'rmoqchiman, chunki vaqtim cheklangan.
- Men xaridor sifatida "poyabzal" kategoriyasini tanlab, shu yo'nalishdagi do'konlar ro'yxatini ko'rmoqchiman, chunki aniq do'kon tanlamagan bo'lishim mumkin.
- Men xaridor sifatida xaritada do'konni bosib, uning kartochkasiga (rasm, qavat, aloqa) o'tmoqchiman.
- Men xaridor sifatida do'konga telefon qilmoqchi yoki Telegram ga o'tmoqchiman (saytdagi havola orqali).
- Men xaridor sifatida joriy aksiyalar ro'yxatini ko'rib, qaysi do'kon aksiya o'tkazayotganini bilmoqchiman.
- Men administrator sifatida yangi do'kon qo'shib, uni qavat va xaritadagi zonaga bog'lamoqchiman, chunki ro'yxat xaritaga mos bo'lishi kerak.
- Men administrator sifatida do'kon ma'lumotini, rasmini va aksiyasini kiritib, o'zgartirmoqchiman, chunki ular o'zgaradi.
- (2-bosqich) Men do'kon egasi sifatida Telegram bot orqali mahsulot, rasm, narx va aksiya joylamoqchiman.

## 5. Funksional talablar
| ID | Talab | Muhimlik | Holat |
|---|---|---|---|
| F1 | Bosh sahifa: qidiruv, kategoriyalarga kirish, markaz haqida qisqa ma'lumot, manzil va ish vaqti | Must | CONFIRMED (bosh sahifa); tarkibi ASSUMPTION |
| F2 | Do'konlar katalogi va kategoriyalar (erkaklar, ayollar, bolalar kiyimi, poyabzal, kosmetika va boshqalar) | Must | CONFIRMED |
| F3 | Qidiruv: do'kon nomi va kategoriya bo'yicha; natija xaritaga bog'langan | Must | CONFIRMED; qavat bo'yicha filtr ASSUMPTION |
| F4 | Qavatlar bo'yicha interaktiv xarita: qavat tanlash, do'konni bosish, tanlangan do'konni rang va nuqta bilan ajratish, masshtab | Must | CONFIRMED; belgilash uslubi OQ 14 |
| F5 | Do'kon kartochkasi: nom, kategoriya, qavat, xaritadagi joyi, aloqa (telefon va Telegram havolasi), do'kon rasmlari | Must | CONFIRMED (rasmlar: OQ 11 qarori); tavsif va ish vaqti ASSUMPTION |
| F6 | Minimal admin panel: do'konlarni qo'shish, o'zgartirish, o'chirish; qavat va xarita zonasiga bog'lash; do'kon rasmlarini yuklash; aksiyalarni boshqarish; kirish faqat markaz administratoriga. MVP da barcha do'kon ma'lumotini faqat administrator boshqaradi | Must | CONFIRMED (do'konlar va joylashuvni boshqarish); rasm yuklash va aksiya boshqaruvi ASSUMPTION (F5, F8 dan kelib chiqadi); kirish tartibi ASSUMPTION; "faqat administrator" vaqtinchalik ASSUMPTION (OQ 10) |
| F7 | Responsive dizayn: telefon, planshet, kompyuter (360 px dan) | Must | CONFIRMED |
| F8 | Aksiyalar: oddiy ro'yxat (nomi, shartlari, muddati, qaysi do'kon); muddati o'tgan aksiya ko'rinmaydi | Must | CONFIRMED (ro'yxat MVP da, OQ 11); maydonlar va muddati o'tganini yashirish ASSUMPTION (TZ dan) |
| F9 | Bosh sahifada markazning asosiy rasmi (demo); premium va minimalistik uslub | Should | ASSUMPTION (3-ustuvorlik) |
| F10 | Ko'p tilli kengayishga tayyorlik: sayt matnlari tilga bog'liq tarzda saqlanadi, keyin rus va ingliz tillari qo'shilishi mumkin. MVP da faqat o'zbek (lotin) | Must | CONFIRMED (OQ 12) |
| F11 | Demo ma'lumotlar haqiqiy ma'lumotdan alohida belgilanadi: har bir demo yozuv ma'lumotda "demo" deb belgilanadi va adminda ko'rinadi; saytda demo ekani haqida ogohlantirish bor | Must | CONFIRMED (alohida belgilash); belgilash shakli va saytdagi ogohlantirish ASSUMPTION |

## 6. Nofunksional talablar
- **Mobil birinchi.** Asosiy foydalanuvchi telefonda (CONFIRMED: ovozli xabar 2). 360 px dan boshlab ishlaydi; xarita barmoq bilan bosiladi va kattalashtiriladi.
- **Tezlik.** Mobil Lighthouse Performance ≥ 80 (ASSUMPTION, TZ dan). Do'kon rasmlari sahifani sekinlashtirmasligi kerak (hajmi cheklanadi, kerakli paytda yuklanadi): "premium" ko'rinish va tezlik bir-biriga zid bo'lishi mumkin.
- **Foydalanuvchilar soni.** Noma'lum. ASSUMPTION: bir vaqtda yuzlab xaridor, bir necha administrator.
- **Xavfsizlik.** Admin panelga faqat kirgan administrator kiradi. 2FA MVP da yo'q (CONFIRMED), shuning uchun parol va kirishga urinishlar sonini cheklash zarur (ASSUMPTION; Faza 3 da aniqlanadi). Admin yuklagan rasm tekshiriladi: faqat ruxsat etilgan rasm turlari va chegaralangan hajm (ASSUMPTION). Parol va kalitlar kodda saqlanmaydi.
- **Shaxsiy ma'lumot.** Xaridordan hech narsa so'ralmaydi (akkaunt yo'q, ASSUMPTION, OQ 13). Do'konning telefon va Telegram havolasi ommaviy ma'lumot sifatida ko'rsatiladi.
- **Til.** MVP da faqat o'zbek (lotin), CONFIRMED (OQ 12). Rus va ingliz tillari keyinroq: tuzilma shunga tayyor bo'lishi kerak (F10). Kirill harflari bilan qidiruv MVP da yo'q (ASSUMPTION).
- **SEO va accessibility.** Asosiy sarlavhalar, sahifa nomlari va tasvirlar uchun matn; to'liq talablar Faza 3 da. ASSUMPTION.
- **Ma'lumot.** Barcha ma'lumot demo va o'ylab topilgan (OQ 1–3); demo ma'lumot haqiqiyidan alohida belgilanadi (F11).

## 7. Doiradan tashqari (Out of scope)
CONFIRMED (MVP da yo'q):
- Telegram bot (keyingi bosqichda do'kon egalari uchun).
- Alohida ijarachi (do'kon egasi) kabineti va do'konlarning mustaqil boshqaruvi.
- Analitika (qidiruv va bosishlarni hisoblash).
- Admin uchun 2FA.
- Marketplace va mahsulotlar katalogi (kartochkada keyinroq 3–5 mahsulot ko'rib chiqiladi).
- Onlayn to'lov (OQ 7).
- Professional va dron videolar (keyingi bosqich).
- Rus va ingliz tillari (keyingi bosqich; tuzilma tayyor bo'ladi).

ASSUMPTION (MVP da yo'q): xaridor akkaunti, QR orqali "siz shu yerdasiz" navigatsiyasi, CSV/Excel import, tadbirlar kalendari, buyurtma va bron, CRM/POS integratsiyasi, loyalty dasturi, kirill harflari bilan qidiruv.

## 8. Ekranlar / sahifalar ro'yxati
| Sahifa | Elementlar | Holat |
|---|---|---|
| Bosh sahifa | Qidiruv maydoni, kategoriyalar, markazning asosiy rasmi, manzil va ish vaqti, xaritaga havola, aksiyalar bloki | F1, F3, F8, F9 |
| Do'konlar | Ro'yxat, kategoriya filtri, qidiruv, har bir do'kon uchun "Xaritada ko'rish" | F2, F3 |
| Xarita | Qavat tanlagich, qavat sxemasi, bosiladigan do'kon zonalari, tanlangan do'kon belgisi, qisqa ma'lumot oynasi | F4 |
| Do'kon kartochkasi | Nom, kategoriya, qavat, xaritadagi joyi, rasmlari, telefon va Telegram havolalari, (demo bo'lsa) demo belgisi | F5, F11 |
| Aksiyalar | Faol aksiyalar ro'yxati (nomi, shartlari, muddati, do'kon) | F8 |
| Admin: kirish | Login va parol | F6 |
| Admin: do'konlar | Do'konlar ro'yxati (demo belgisi bilan), qo'shish va tahrirlash formasi, qavat va zonani tanlash, rasm yuklash | F6, F11 |
| Admin: aksiyalar | Aksiyalar ro'yxati, qo'shish va tahrirlash formasi | F6, F8 |

## 9. Texnik yo'nalish (Faza 3 da to'ldiriladi)
Batafsil: `ARCHITECTURE.md`, `decisions.md`.

## 10. Xavf va taxminlar
| # | Xavf yoki taxmin | Ta'siri | Hozirgi javob |
|---|---|---|---|
| 1 | Haqiqiy qavat rejalari va do'konlar ro'yxati yo'q | Xarita faqat namuna bo'ladi | Demo sxemalar chizamiz, demo ma'lumotni alohida belgilaymiz va hujjatlarda ochiq aytamiz (OQ 1–2, F11) |
| 2 | Do'konlarning mustaqil yangilashi MVP da bajarilmaydi | Birinchi versiyada ma'lumotni faqat administrator kiritadi, shuning uchun u eskirishi mumkin | Dasturchi vaqtinchalik MVP qarori sifatida qabul qildi (ASSUMPTION); 2-bosqichda bot |
| 3 | Muddat 1–2 hafta, TZ esa 8–13 hafta uchun yozilgan; MVP ga aksiyalar va do'kon rasmlari qo'shildi | Hamma narsani qilib bo'lmaydi | MVP chegarasi qat'iy; Should faqat vaqt qolsa |
| 4 | Premium dizayn va tezlik zid bo'lishi mumkin | Lighthouse ≥ 80 bajarilmay qolishi | Rasmlarni siqish va hajmini cheklash, video MVP dan chiqarilgan |
| 5 | "To'lov moslashgan" va "turetskiy" noaniq | Noto'g'ri funksiya qurilishi | Qaror qilinmadi, OQ 7 va 8 |
| 6 | Ovozli xabar transkripsiyasi noto'g'ri bo'lishi mumkin | Talab noto'g'ri tushunilishi | Har bir noaniq joy ASSUMPTION yoki OQ sifatida yozilgan |
| 7 | Admin panel 2FA siz va rasm yuklaydi | Hisobni egallab olish yoki zararli fayl yuklash xavfi | Parol, urinishlarni cheklash, rasm turi va hajmini tekshirish; Faza 3 da ko'rib chiqiladi |
| 8 | Kontent eskirishi | Sayt ishonchini yo'qotadi | Kim mas'ul ekani noma'lum (OQ 4); 2-bosqichda do'konlar o'zi yangilaydi |
