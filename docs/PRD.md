# PRD — Product Requirements Document

> Faza 1 da birinchi versiya (nima va nega), Faza 3 da batafsil versiya.
> Stakeholder hal qilishi kerak bo'lgan savollar → `OPEN_QUESTIONS.md`. Taxminlar **ASSUMPTION** deb belgilanadi.

- **Versiya:** 0.3 · **Sana:** 2026-12-23 · **Holat:** draft (Faza 3 qarorlari kiritildi)
- **0.3 o'zgarishi (2026-12-23):** Faza 3 da dasturchi tasdiqlagan qarorlar: 10 admin va ikki rol (F6), yuklama (6-bo'lim), texnik yo'nalish (9-bo'lim), real muddat va yangi xavflar (10-bo'lim). Funksional talablar ro'yxati va MoSCoW o'zgarmadi.
- **0.2 o'zgarishi (2026-12-20):** `RESEARCH.md` 5-bo'lim (T5) bo'yicha MoSCoW qayta tasniflandi, dasturchi tasdiqladi (CONFIRMED). F3, F4, F5 ning Must qismi o'z raqamida qoldi; ajratilgan qismlar F3b, F4b, F5b. `RESEARCH.md` ularni F3a, F4a, F5a deb ataydi: ma'nosi bir.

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
| Markaz administratori | Markaz marketingi yoki ma'muriyati xodimi. MVP da barcha do'kon va aksiya ma'lumotini faqat shu xodim boshqaradi (CONFIRMED, vaqtinchalik); xodimlar soni 10 tagacha (CONFIRMED, dasturchi 2026-12-23), ikki rol: bosh admin va kontent admin | Do'konlar, ularning xaritadagi joyi, rasmlari va aksiyalarni kiritish va yangilash |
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
| F3 | Qidiruv: do'kon nomi va kategoriya bo'yicha; natija xaritaga bog'langan. Matn normallashtiriladi: `o'`, `g'` uchun apostrof variantlari (`'`, U+2018, U+02BB) bir xil topiladi | Must | CONFIRMED; normallashtirish: T5 (RESEARCH 4.5, 5.2) |
| F3b | Qidiruvda qavat bo'yicha filtr; A–Z ro'yxat; "faqat aksiyali" filtri | Could | T5 taklifi, dasturchi tasdiqladi; avval ASSUMPTION edi |
| F4 | Qavatlar bo'yicha interaktiv xarita: qavat tanlash, do'konni bosish, tanlangan do'konni rang va nuqta bilan ajratish; qisqa ma'lumot oynasi | Must | CONFIRMED; belgilash uslubi OQ 14; minimal qabul mezoni OQ 25. Zaxira: qavat yorlig'i har kartochkada (F5). Faza 3 boshida 1 kunlik prototip |
| F4b | Xarita masshtabi (kattalashtirish, siljitish) | Should | T5 taklifi: mobilda tekshirilmagan (RESEARCH 4.1); avval F4 ichida Must edi | **KESILDI 2026-12-26** (dasturchi tasdiqladi; keyinroq qo'shish mumkin, docs/decisions.md) |
| F5 | Do'kon kartochkasi: nom, kategoriya, qavat, xaritadagi joyi, aloqa (telefon `tel:` va Telegram `t.me` havolasi), 1 ta asosiy do'kon rasmi. Do'konning o'z URL i bor | Must | CONFIRMED (rasm: OQ 11 qarori; soni 1 ta: T5); tavsif va ish vaqti ASSUMPTION |
| F5b | Do'kon rasmlari galereyasi (bir nechta rasm); "Ulashish" tugmasi | Could | T5 taklifi, dasturchi tasdiqladi | **KESILDI 2026-12-26** (dasturchi tasdiqladi; keyinroq qo'shish mumkin, docs/decisions.md) |
| F6 | Minimal admin panel: do'konlarni qo'shish, o'zgartirish, o'chirish; qavat va xarita zonasiga bog'lash; do'kon rasmini yuklash (1 ta; faqat ruxsat etilgan tur va hajm); aksiyalarni boshqarish; kirish faqat markaz administratoriga; kirishga urinishlar soni cheklanadi; ikki rol: bosh admin (adminlar, qavatlar, zonalar, kategoriyalar) va kontent admin (do'konlar, aksiyalar); zona ko'pburchaklarini admin chizmaydi, ular demo-ma'lumot skriptida beriladi (ASSUMPTION, OQ 36). MVP da barcha do'kon ma'lumotini faqat administrator boshqaradi | Must | CONFIRMED (do'konlar va joylashuvni boshqarish); rasm yuklash va aksiya boshqaruvi ASSUMPTION (F5, F8 dan kelib chiqadi); kirish tartibi ASSUMPTION; ikki rol CONFIRMED (2026-12-23); "faqat administrator" vaqtinchalik ASSUMPTION (OQ 10) |
| F7 | Responsive dizayn: telefon, planshet, kompyuter (360 px dan) | Must | CONFIRMED |
| F8 | Aksiyalar: oddiy ro'yxat (nomi, shartlari, muddati, qaysi do'kon); muddati o'tgan aksiya ko'rinmaydi | Must | CONFIRMED (ro'yxat MVP da, OQ 11); maydonlar va muddati o'tganini yashirish ASSUMPTION (TZ dan) |
| F9 | Bosh sahifada markazning asosiy rasmi (demo); premium va minimalistik uslub | Should | ASSUMPTION (3-ustuvorlik) | **KESILDI 2026-12-26** (dasturchi tasdiqladi; keyinroq qo'shish mumkin, docs/decisions.md) |
| F10 | Ko'p tilli kengayishga tayyorlik: sayt matnlari kodda emas, bitta joyda (kalit va matn) saqlanadi. MVP da faqat o'zbek (lotin); til almashtirgich va rus/ingliz matni yo'q | Must | CONFIRMED (OQ 12); minimal shakl: T5; alifbo islohoti OQ 22 |
| F11 | Demo ma'lumotlar haqiqiy ma'lumotdan alohida belgilanadi: har bir demo yozuv ma'lumotda "demo" deb belgilanadi va adminda ko'rinadi; saytda demo ekani haqida ogohlantirish bor | Must | CONFIRMED (alohida belgilash); belgilash shakli va saytdagi ogohlantirish ASSUMPTION |

## 6. Nofunksional talablar
- **Mobil birinchi.** Asosiy foydalanuvchi telefonda (CONFIRMED: ovozli xabar 2). 360 px dan boshlab ishlaydi; xarita barmoq bilan bosiladi; kattalashtirish va siljitish F4b (Should).
- **Tezlik.** Mobil Lighthouse Performance ≥ 80 (ASSUMPTION, TZ dan). Do'kon rasmlari sahifani sekinlashtirmasligi kerak (hajmi cheklanadi, kerakli paytda yuklanadi): "premium" ko'rinish va tezlik bir-biriga zid bo'lishi mumkin.
- **Foydalanuvchilar soni.** Dasturchi (2026-12-23): 10 ta administrator va 10 000 foydalanuvchiga mo'ljallangan (CONFIRMED); bir vaqtdagi soni noma'lum. ASSUMPTION: kuniga 10 000 anonim tashrif; eng gavjum soatda taxminan 50 ta bir vaqtdagi tashrif buyuruvchi (hisob: har tashrifda 5 sahifa, tashrifning 10% i eng gavjum soatda, tashrif 3 daqiqa; o'lchanmagan, OQ 37). Katalog asosan o'qiladi, shuning uchun keshlash mumkin.
- **Xavfsizlik.** Admin panelga faqat kirgan administrator kiradi. 2FA MVP da yo'q (CONFIRMED), shuning uchun parol va kirishga urinishlar sonini cheklash zarur (ASSUMPTION; Faza 3 da aniqlanadi). Admin yuklagan rasm tekshiriladi: faqat ruxsat etilgan rasm turlari va chegaralangan hajm (ASSUMPTION). Parol va kalitlar kodda saqlanmaydi. Tasdiqlangan chora ro'yxati: `ARCHITECTURE.md` 5-bo'lim (dasturchi, 2026-12-23).
- **Shaxsiy ma'lumot.** Xaridordan hech narsa so'ralmaydi (akkaunt yo'q, ASSUMPTION, OQ 13). Do'konning telefon va Telegram havolasi ommaviy ma'lumot sifatida ko'rsatiladi.
- **Til.** MVP da faqat o'zbek (lotin), CONFIRMED (OQ 12). Rus va ingliz tillari keyinroq: tuzilma shunga tayyor bo'lishi kerak (F10). Kirill harflari bilan qidiruv MVP da yo'q (ASSUMPTION).
- **SEO va accessibility.** Asosiy sarlavhalar, sahifa nomlari va tasvirlar uchun matn; to'liq talablar Faza 3 da. ASSUMPTION.
- **Bo'sh, yuklanish va xato holatlari (Must, T5).** Ro'yxat, qidiruv va xaritada ma'lumot bo'lmasa, yuklanayotgan yoki xato bo'lsa, tushunarli xabar ko'rsatiladi ("Hech narsa topilmadi"). Sabab: Toshkent City Mall saytida "Loading..." va `/undefined` havolalar kuzatildi (RESEARCH 1.1).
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

T5 bo'yicha (dasturchi tasdiqladi, 2026-12-20):
- **Could (keyingi versiya):** Telegram bot va do'kon egasi kabineti; rus va ingliz matni; professional video; admin 2FA; QR belgilar; analitika va KPI o'lchash; F3b (qavat filtri, A–Z, "faqat aksiyali"); F5b (galereya).
- **Won't (hozircha kiritilmaydi):** tadbirlar (events) bo'limi (OQ 24, buyurtmachi); marketplace va onlayn to'lov; mobil ilova va loyalty; BLE, UWB, IoT va Wi-Fi analitika; AI chatbot; kirill yozuvida qidiruv.

ASSUMPTION (MVP da yo'q): xaridor akkaunti, QR orqali "siz shu yerdasiz" navigatsiyasi, CSV/Excel import, tadbirlar kalendari, buyurtma va bron, CRM/POS integratsiyasi, loyalty dasturi, kirill harflari bilan qidiruv.

## 8. Ekranlar / sahifalar ro'yxati
| Sahifa | Elementlar | Holat |
|---|---|---|
| Bosh sahifa | Qidiruv maydoni, kategoriyalar, markazning asosiy rasmi, manzil va ish vaqti, xaritaga havola, aksiyalar bloki | F1, F3, F8, F9 |
| Do'konlar | Ro'yxat, kategoriya filtri, qidiruv, har bir do'kon uchun "Xaritada ko'rish" | F2, F3 |
| Xarita | Qavat tanlagich, qavat sxemasi, bosiladigan do'kon zonalari, tanlangan do'kon belgisi, qisqa ma'lumot oynasi | F4 |
| Do'kon kartochkasi | Nom, kategoriya, qavat, xaritadagi joyi, rasm, telefon va Telegram havolalari, (demo bo'lsa) demo belgisi | F5, F11 |
| Aksiyalar | Faol aksiyalar ro'yxati (nomi, shartlari, muddati, do'kon) | F8 |
| Admin: kirish | Login va parol | F6 |
| Admin: do'konlar | Do'konlar ro'yxati (demo belgisi bilan), qo'shish va tahrirlash formasi, qavat va zonani tanlash, rasm yuklash | F6, F11 |
| Admin: aksiyalar | Aksiyalar ro'yxati, qo'shish va tahrirlash formasi | F6, F8 |

## 9. Texnik yo'nalish
Tasdiqlangan (dasturchi, 2026-12-23): Django monolit; PostgreSQL (Neon Free); xarita oddiy SVG; kichik faqat o'qiydigan JSON; rasmlar bazada; hosting Render Free; ikki admin roli; bekap: demo ma'lumotni skriptdan qayta yaratish va topshirishdan oldin qo'lda eksport. Real talab emas, arxitektura taxmini: do'kon↔kategoriya N:M, do'kon→zonalar 1:N.
Batafsil: `ARCHITECTURE.md`, `STAGES.md`, `decisions.md`.

## 10. Xavf va taxminlar
| # | Xavf yoki taxmin | Ta'siri | Hozirgi javob |
|---|---|---|---|
| 1 | Haqiqiy qavat rejalari va do'konlar ro'yxati yo'q | Xarita faqat namuna bo'ladi | Demo sxemalar chizamiz, demo ma'lumotni alohida belgilaymiz va hujjatlarda ochiq aytamiz (OQ 1–2, F11) |
| 2 | Do'konlarning mustaqil yangilashi MVP da bajarilmaydi | Birinchi versiyada ma'lumotni faqat administrator kiritadi, shuning uchun u eskirishi mumkin | Dasturchi vaqtinchalik MVP qarori sifatida qabul qildi (ASSUMPTION); 2-bosqichda bot |
| 3 | Muddat dastlab 1–2 hafta deb taxmin qilingan edi (hozir: topshirish 26-dekabr, 21–23 soat, 9-xavf), TZ esa 8–13 hafta uchun yozilgan; MVP ga aksiyalar va do'kon rasmlari qo'shildi | Hamma narsani qilib bo'lmaydi | MVP chegarasi qat'iy; Should faqat vaqt qolsa. Vaqt yetmasa kesish tartibi: F9, so'ng F4b, so'ng F5b (Must dan hech narsa o'z-o'zidan kesilmaydi; RESEARCH 5.5) |
| 4 | Premium dizayn va tezlik zid bo'lishi mumkin | Lighthouse ≥ 80 bajarilmay qolishi | Rasmlarni siqish va hajmini cheklash, video MVP dan chiqarilgan |
| 5 | "To'lov moslashgan" va "turetskiy" noaniq | Noto'g'ri funksiya qurilishi | Qaror qilinmadi, OQ 7 va 8 |
| 6 | Ovozli xabar transkripsiyasi noto'g'ri bo'lishi mumkin | Talab noto'g'ri tushunilishi | Har bir noaniq joy ASSUMPTION yoki OQ sifatida yozilgan |
| 7 | Admin panel 2FA siz va rasm yuklaydi | Hisobni egallab olish yoki zararli fayl yuklash xavfi | Parol, urinishlarni cheklash, rasm turi va hajmini tekshirish; Faza 3 da ko'rib chiqiladi |
| 8 | Kontent eskirishi | Sayt ishonchini yo'qotadi | Kim mas'ul ekani noma'lum (OQ 4); 2-bosqichda do'konlar o'zi yangilaydi |
| 9 | Topshirish 26-dekabrda, ish vaqti 21–23 soat (bugun 5, 25 va 26-dek 8–9 soat) | Hamma Must ni va hujjatlarni sig'dirish qiyin | 4 bosqichli reja, 25-dek kechasi nazorat nuqtasi, kesish tartibi (`STAGES.md`); Must ni faqat dasturchi kesadi |
| 10 | Bepul hosting uxlaydi (Render ~1 daqiqa, Neon 5 daqiqadan keyin) | Birinchi ochilish sekin; baholovchi uxlab yotgan saytni ochishi mumkin | README da ochiq yoziladi; uyg'onish deploydan keyin o'lchanadi (OQ 32, 33) |
| 11 | SVG xaritada kichik zonani telefonda bosish qiyin; prototip yo'q | F4 ning asosiy tajribasi | Xarita prototipi erta (OQ 25); ro'yxat zaxirasi |
| 12 | Rasmlar bazada, Neon 1 GB limitidan joy oladi | Do'kon soni ko'paysa limit tugaydi | Hajm chegarasi; keyin tashqi saqlash (`decisions.md`) |
| 13 | Zona va do'kon qoidalari (zonasiz do'kon mumkin, do'konsiz zona mumkin emas) real talab emas | Haqiqiy ma'lumot boshqacha bo'lishi mumkin | ASSUMPTION; OQ 29 |
