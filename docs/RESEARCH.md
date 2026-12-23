# Research

> Faza 2. Har bir fakt manba havolasi va tekshirilgan sana bilan. Faktlar va fikrlar alohida.

- **Sana:** 2026-12-20 (Sessiya A boshlandi)
- **Holat:** reja tasdiqlangan (2026-12-20, 17:48). Sessiya A (T1, T3) bajarilmoqda; B va C hali boshlanmagan.

## 0. Research rejasi (tasdiqlangan)

### 0.1 Tasdiqlash va aniqlashtirishlar (2026-12-20)
- Dasturchi rejani tasdiqladi.
- "Dubay City Mall": dasturchi **The Dubai Mall** deb aniqlashtirdi (rasmiy saytni tadqiqot topadi).
- "MallSini": hali aniqlanmagan. Topilmasa yoki bir nechta variant chiqsa, boshqa sayt o'rniga qo'yilmaydi, OPEN QUESTION bo'ladi.
- T2 uchun suhbat (5–7 odam) **qo'shilmaydi**.
- Qo'shimcha 2 ta loyihani AI tanlaydi (biri Toshkent yoki Markaziy Osiyodan, biri xalqaro; sayti ochiq, do'kon qidiruvi va xaritasi bor). Tanlov sababi hujjatda yoziladi.

### 0.2 Qoidalar
| Talab | Qanday ta'minlanadi |
|---|---|
| Fakt to'qilmaydi | Fakt faqat manba bilan yoziladi. Manba topilmasa fakt yozilmaydi. Nomzod sayt va vositalar tadqiqotda topiladi, xotiradan emas |
| Taxmin fakt emas | Belgilar: **FAKT** (manba va sana), **KUZATUV** (saytda ko'rilgan, sana bilan), **TAXMIN** (ASSUMPTION), **FIKR** (faqat tavsiya bo'limida) |
| Havola va sana | `[nom](url)` va "tekshirildi: sana"; manbaning o'z sanasi ma'lum bo'lsa, u ham |
| Qarama-qarshilik | Alohida "Qarama-qarshiliklar" bo'limi: ikkala manba, qaysi biri yangiroq, nega farq qilishi mumkin. Biri tanlab olinmaydi |
| Aniqlanmagan masala | `OPEN_QUESTIONS.md` ga OQ 15 dan boshlab |
| Qayta ochilmaydi | PRD dagi CONFIRMED qarorlar o'zgarmaydi; dalil zid chiqsa, belgilanadi va qaror dasturchiga qoladi |

**Dalil darajasi (T5 uchun).** A: rasmiy yoki birlamchi manba, yoki sanalgan KUZATUV. B: bir nechta mustaqil manba. C: bitta ikkilamchi manba yoki sotuvchi da'vosi. D: taxmin.

### 0.3 Byudjet qoidasi ($5 jami, `ai-log/COSTS.md`)
Tokenlar va narx AI ga ko'rinmaydi, shuning uchun "oshsa to'xtayman" deb va'da qilib bo'lmaydi. Qoida:
1. Faqat bepul manba va vositalar. Pullik xizmat dasturchi ruxsatisiz ishlatilmaydi.
2. Qat'iy hajm: jami taxminan 40 sahifa (T1 ≈ 12, T2 ≈ 8, T3 ≈ 8, T4 ≈ 12; T5 yangi manbasiz). Qidiruvlar soni ham hisoblanadi va hujjatda yoziladi.
3. Har sessiyadan keyin to'xtab, AI qilingan qidiruv va sahifa sonini aytadi; dasturchi o'z vositasida sarfni tekshiradi (Claude Code: `/cost` yoki `/usage`) va raqamni yuboradi. Raqam bo'lmasa, `COSTS.md` ga `Unknown`.
4. Dasturchi jami sarf $3 dan oshganini ko'rsatsa, keyingi sessiya boshlanmaydi.

### 0.4 Tadqiqotlar

**T1. Raqobatchilar tahlili (5 sayt)**
| | |
|---|---|
| Maqsad | Toshkent City Mall, The Dubai Mall, MallSini va 2 ta qo'shimcha saytda do'kon topish, xarita, kartochka, aksiya va mobil tajribani ko'rish |
| Savollar | Qidiruv va filtr? Xarita turi va do'konni belgilash uslubi (OQ 14)? Kartochka maydonlari? Aksiyalar? 360 px da ishlashi? Mobil tezlik? Tillar? Ma'lumot yangiligi? Qavat va do'kon soni (demo hajmi uchun)? |
| Manbalar | Saytlarning o'zi (KUZATUV: bir xil 5 ta vazifa, bosishlar soni); mumkin bo'lsa bepul PageSpeed Insights; brauzer vositalari |
| Natija | Mezonlar jadvali (har katak havola va sana bilan); "nimani olamiz / nimadan qochamiz" (FIKR alohida) |
| Hujjat | RESEARCH.md, 1-bo'lim |

Cheklov: JavaScript bilan chizilgan xaritani sahifa o'quvchisi ko'rmasligi mumkin; admin panel tashqaridan ko'rinmaydi; raqobatchi matn, rasm va skrinshotlari ko'chirilmaydi.

**T2. Foydalanuvchi muammolarini o'rganish**
| | |
|---|---|
| Maqsad | Tashrif buyuruvchilarning do'kon topish va ma'lumot olishdagi muammolarini dalil bilan aniqlash |
| Savollar | Do'kon topishdagi asosiy muammolar? Eskirgan ma'lumot qanchalik uchraydi? Mobil xaritada nima qiyin? Yozuv xatolari bilan qidiruv? Bog'lanish talabi? Toshkentga xos muammolar? |
| Manbalar | Ochiq foydalanuvchi sharhlari, ochiq tadqiqotlar va UX maqolalari, savdo markazlari haqidagi ochiq hisobotlar. Sharhlar o'z so'zimizda umumlashtiriladi, shaxs aniqlanmaydi |
| Natija | Muammolar ro'yxati: manbalar soni, dalil darajasi (A–D), bog'liq PRD talabi. Natija **gipoteza**, statistik xulosa emas |
| Hujjat | RESEARCH.md, 2-bo'lim |

**T3. Smart shopping mall va digital mall yechimlari**
| | |
|---|---|
| Maqsad | Savdo markazlarida qanday raqamli yechimlar qo'llanishi va ulardan qaysilari MVP, 2-bosqich yoki 3-bosqichga mosligini aniqlash |
| Savollar | "Smart mall" va "digital mall" ta'riflari (farq qilishi mumkin)? Yechimlar: raqamli katalog, indoor navigatsiya, QR navigatsiya, ilova va loyalty, analitika, onlayn marketplace. Har biri nimani talab qiladi (qurilma, sotuvchi, narx)? Foydasi dalil bilan bormi? |
| Manbalar | Sanoat tashkilotlari va ochiq hisobotlar, ochiq akademik maqolalar, texnologiya hujjatlari, sotuvchi saytlari (faqat C daraja, sotuvchi da'vosi), yangiliklar |
| Natija | Yechimlar jadvali: nima qiladi · nima kerak · narx yoki bepul limit · dalil (sotuvchi da'vosi va mustaqil dalil alohida) · bizga mosligi (MVP / 2-bosqich / 3-bosqich / byudjetga sig'maydi) |
| Hujjat | RESEARCH.md, 3-bo'lim |

**T4. Texnologik va funksional imkoniyatlarni taqqoslash** (tavsiya yo'q, faqat taqqoslash)
| | |
|---|---|
| Maqsad | Faza 3 (stack va arxitektura) uchun faktlar |
| Savollar | Funksional: PRD F1–F11 bozorda qanchalik uchraydi. Texnik: (a) xarita usullari, mobilda siljitish, do'kon-zona bog'lash, demo qavat sxemasini bepul vositada chizish; (b) kamida 2 ta stack varianti (TZ taklifi Next.js/React + PostgreSQL ham), bepul hosting limitlari, deploy va rollback, dasturchi uchun o'rganish hajmi; (c) admin yo'li; (d) rasm formati, kechiktirib yuklash, Lighthouse ≥ 80; (e) admin xavfsizligi (2FA siz); (f) ko'p tilga tayyor tuzilma va o'zbek lotin yozuvida qidiruv (o', g' belgilari); (g) `tel:` va `t.me` havolalari; (h) demo rasm litsenziyasi |
| Manbalar | Rasmiy hujjat va narx sahifalari (sanasi bilan), kutubxona repozitoriylari (litsenziya, oxirgi reliz), web.dev, MDN, OWASP, Telegram hujjatlari, Unicode manbalari |
| Natija | Taqqoslash jadvallari: variant · afzallik · kamchilik · bepul limit yoki narx · manba · sana. Pullik variantlar faqat ma'lumot sifatida va "ruxsatsiz ishlatilmaydi" belgisi bilan |
| Hujjat | RESEARCH.md, 4-bo'lim (4.1 xarita, 4.2 stack va hosting, 4.3 admin, 4.4 rasm va tezlik, 4.5 xavfsizlik va til) |

**T5. MVP funksiyalarini dalillar asosida baholash**
| | |
|---|---|
| Maqsad | F1–F11 uchun T1–T4 dalillari bilan "qo'llab-quvvatlanadi / zid / dalil yetarli emas" xulosasi |
| Savollar | Raqobatchilarning nechtasida bor (n/5)? Qaysi foydalanuvchi muammosini hal qiladi (T2)? Dalil darajasi (A–D)? Murakkabligi 1–2 haftaga sig'adimi (FIKR, alohida ustun)? Ustuvorlikni o'zgartirish taklif qilinadimi? |
| Manbalar | Faqat T1–T4 da to'plangan va manbalangan ma'lumot; yangi qidiruv yo'q |
| Natija | Baholash jadvali va PRD uchun **taklif** ro'yxati. Dalil yo'q joy "dalil yetarli emas" va OQ |
| Hujjat | RESEARCH.md, 5-bo'lim; PRD ga o'zgarish faqat taklif sifatida va dasturchi tasdig'idan keyin |

### 0.5 Tartib
- **Sessiya A:** T1, T3. **Sessiya B:** T2, T4. **Sessiya C:** T5, tavsiya (FIKR), qarama-qarshiliklar, OQ larni yakunlash.
- Har sessiya oxirida to'xtab hisobot beriladi (0.3, 3-band).
- Oldingi R1–R9 rejasi shu rejaga qo'shildi: R1 → T1, R2 → T3 va T4a, R3–R7 → T4, R9 → T1 va T4h. R8 (Telegram) T4g ga kirdi.

### 0.6 Sarf hisobi (tadqiqot jarayonida to'ldiriladi)
| Sessiya | Qidiruvlar soni | Ochilgan sahifalar soni | Dasturchi bergan sarf (/cost) |
|---|---|---|---|
| A | | | Unknown |
| B | | | Unknown |
| C | | | Unknown |

## 1. Raqobatchilar va o'xshash loyihalar (T1)

**Usul va cheklov.** Dasturchi bergan 5 ta havola WebFetch orqali o'qildi (2026-12-20). WebFetch sahifaning matn nusxasini qaytaradi (ba'zilari "stored copy", vaqti ko'rsatilgan), JavaScript bilan chizilgan xarita va ro'yxatlarni ko'rmaydi. Shuning uchun "ko'rinmadi" degani "yo'q" degani EMAS. Telefon ekranida real tekshiruv o'tkazilmadi, shuning uchun mobil tajriba bo'yicha KUZATUV yo'q (OQ 15). Manbalar sanasi: hammasi tekshirildi 2026-12-20.

### 1.1 Loyihalar (hammasi KUZATUV, dalil darajasi A, faqat matn nusxasi bo'yicha)

| | Toshkent City Mall | Dostyk Plaza (Almaty) | Dubai Mall | Mall of the Emirates | Mall of İstanbul |
|---|---|---|---|---|---|
| Rasmiy sayt | [tcmall.uz/en](https://tcmall.uz/en) | [dostykplaza.kz](https://dostykplaza.kz/) | [thedubaimall.com](https://thedubaimall.com/en/shop) | [malloftheemirates.com](https://www.malloftheemirates.com/en) | [mallofistanbul.com.tr](https://www.mallofistanbul.com.tr/) |
| Do'kon qidiruvi | `/en/search` havolasi bor, qidiruv maydoni ko'rinmadi | Qidiruv maydoni ko'rinmadi; "Shopping gid" ro'yxati `/stores/` | Qidiruv paneli bor, nusxada natija 0 (All/Shop/Offers/Events tablari); toifa havolalari bor (Fashion, Beauty, Toys...) | Bosh sahifada ko'rinmadi; `/en/stores` havolasi bor | Qidiruv ikonkasi bor, maydon ko'rinmadi; `/magazalar` |
| Interaktiv xarita | `/en/scheme` sahifasi bor, nusxada bo'sh (sarlavhadan boshqa tarkib yo'q) | Umumiy xarita yo'q; har do'kon uchun alohida sxema (`scheme.php?firmId=...`) | Xarita sahifasi va ichki xarita ("View interactive map") bor | "Mall Map" havolasi (`/en/map`); bosh sahifada statik rasm | `/kat-planlari` (qavat rejalari) havolasi bor, xarita ko'rinmadi |
| Qavat bo'yicha | Qavat filtri ko'rinmadi; faqat "1 etaj" (yo'qotilgan buyumlar) | 1, 2, 3-qavat do'kon nomi yonida yoziladi | Qavat filtri yo'q (toifa va A–Z filtri bor) | Ko'rinmadi | Do'kon kartasida joy yorlig'i ("2. Kat") |
| Do'kon kartasi | Ko'rinmadi ("Loading...") | Faqat nom va qavat (bosh sahifa nusxasida) | Brend nomi, qisqa tavsif, "Find out more" (faqat tanlangan 8 ta) | Ko'rinmadi | Nom, joy yorlig'i, "Detay" |
| Aksiya va tadbirlar | Aksiya sahifasi ko'rinmadi; "Loyalty program" bloki bor | Alohida sahifa yo'q; yangiliklar (`/news/`): 3 ta yozuv sanalari bilan | `/en/offers`, `/en/events` bor; nusxada bo'sh | `/en/offers`, `/en/events`; bosh sahifada 10 slaydli "Happening now" | `/firsatlar`, `/etkinlikler`; mazmuni ko'rinmadi |
| Tillar | UZ, RU, EN | RU, KZ, EN | EN, AR (menyuda FR, DE ham) | EN, AR | TR, EN |
| Mobil ilova | Ko'rinmadi | Yo'q | Bor (App Store, Google Play, AppGallery) | Bor (iOS, Android) | Bor: MOİAPP (yo'l topish, Wi-Fi) |
| Mobil veb | Aniqlanmadi (OQ 15) | `viewport` meta bor, boshqa narsa tekshirilmadi | Aniqlanmadi | Aniqlanmadi | Aniqlanmadi |
| Kuchli tomoni (KUZATUV) | 3 tilli (UZ bor), toifa bo'yicha katalog URL lari (`/catalog/shops`...) | Har do'konda sxema sahifasi; yangiliklar sanalangan | Toifa, A–Z va "faqat aksiyali" filtrlari; bitta qidiruvda do'kon, aksiya, tadbir | Aksiya va tadbirlar bosh sahifada; ilova | Do'kon kartasida joy yorlig'i; ilova orqali yo'l topish |
| Zaif tomoni (KUZATUV) | "Loading..." placeholderlar; ba'zi havolalar `/en/undefined`; tadbir va ro'yxatlar yuklanmagan | Qidiruv va umumiy xarita ko'rinmadi; faqat nom va qavat; footer 2022 | Nusxada ro'yxatlar bo'sh; qavat filtri yo'q | Bosh sahifada qidiruv va do'kon kartalari ko'rinmadi | Qidiruv natijasi "topilmadi" yozuvi; xarita ko'rinmadi |
| Sana va manba | [en](https://tcmall.uz/en), [scheme](https://tcmall.uz/ru/scheme), 2026-12-20 | [bosh sahifa](https://dostykplaza.kz/), 2026-12-20 | [shop](https://thedubaimall.com/en/shop), [dine](https://thedubaimall.com/en/dine-directory), 2026-12-20 | [bosh sahifa](https://www.malloftheemirates.com/en), 2026-12-20 | [bosh sahifa](https://www.mallofistanbul.com.tr/), nusxa 2026-12-19 |

Qo'shimcha FAKT (Dubai Mall): oshxona katalogi sahifasida filtrlar bor: toifa (Restaurant, Café, Fast Food...), A–Z, "faqat aksiyali"; qavat filtri yo'q ([dine-directory](https://thedubaimall.com/en/dine-directory), 2026-12-20). Nomi: 2023 yil yanvaridan "Dubai Mall" ([Wikipedia nusxasi](https://wikiwand.com/EN/Dubai_Mall), 2026-12-20, ikkilamchi manba, daraja C).

### 1.2 Tekshirilmagan yoki topilmagan
- **MallSini: ro'yxatdan chiqarildi** (dasturchi qarori, 2026-12-20; rasmiy sayt o'qilmadi, boshqa sayt o'rniga qo'yilmadi). Tahlil jadvaliga kirmaydi. Faqat ishlab chiquvchi kompaniya tavsifi bor: ilova, Jakarta va Singapurda 30+ mall, 6000+ do'kon ([digitalmesh.com](https://digitalmesh.com/project-showcase-detail-mallsini.php), sana ko'rsatilmagan, daraja C). Tahlilga kiritilmadi.
- Dostyk Plaza, Mall of the Emirates, Mall of İstanbul uchun `/stores`, `/map`, `/offers` sahifalari ichi alohida ochilmadi, faqat bosh sahifa nusxasi o'qildi. Ichki sahifalar haqida xulosa yo'q.

### 1.3 Qarama-qarshi yoki shubhali
| Nima | Manba A | Manba B | Izoh |
|---|---|---|---|
| Dubai Mall qidiruvi | Sahifada qidiruv paneli bor | Natija hamma tabda 0 | Ehtimol JavaScript hali yuklanmagan nusxa (TAXMIN); real brauzerda tekshirish kerak |
| Toshkent City Mall xaritasi | Menyuda "scheme" havolasi bor | Sahifa nusxasida tarkib yo'q | Xarita bor-yo'qligi aniq emas (OQ 15) |

### 1.4 Ochiq savollar (OPEN_QUESTIONS.md ga kiritilgan)
- **OQ 15:** Telefon (360 px) va kompyuterda xarita, qidiruv va aksiyalarni haqiqiy brauzerda tekshirish (Claude in Chrome yoki dasturchi o'zi). Kim va qachon?
- ~~OQ 16~~ (hal qilindi 2026-12-20): MallSini ro'yxatdan chiqarildi. Jadvaldagi 5 ta sayt dasturchi bergan havolalardan olingan.

### 1.5 Mall portal uchun 5 ta g'oya (FIKR; ustida turgan KUZATUV bilan)
1. **Qidiruv bitta joyda: do'kon, aksiya, tadbir.** Dubai Mall qidiruvida shu uch tur bitta panelda (tab sifatida). Bizda F3 va F8 ni bitta qidiruvga bog'lash mumkin.
2. **Toifa + A–Z + "faqat aksiyali" filtri.** Dubai Mall oshxona katalogida bor. MVP uchun oddiy va arzon (ma'lumotlar bazasi filtri).
3. **Qavat yorlig'i har do'kon kartasida.** Dostyk Plaza va Mall of İstanbul do'kon yonida qavatni ko'rsatadi. Bu to'liq xaritadan oldin ham foydali (F5 ga zaxira).
4. **Har do'konga o'z "joylashuv" sahifasi/havolasi.** Dostyk Plaza'da do'kon uchun alohida sxema sahifasi bor. Bizda do'kon kartasidagi xarita markeri va ulashiladigan URL.
5. **Tushunarli xato holati va yuklanish.** Toshkent City Mall nusxasida "Loading..." va `/undefined` havolalari. Bizda: ro'yxat bo'sh bo'lsa ham xabar, xato bo'lsa fallback matn, demo-ma'lumot belgisi (F11).

Bular tavsiya, PRD ga faqat dasturchi tasdig'idan keyin o'tadi.

## 2. Foydalanuvchi muammolari (T2)

> **Holat:** haqiqiy foydalanuvchi intervyusi **o'tkazilmagan** (rejada "qo'shma" deyilgan). Quyidagi muammolar tasdiqlangan fakt EMAS: ular **GIPOTEZA**. Faktlar faqat ochiq manbalardan, har biri manba va sana bilan. O'zbekiston savdo markazlari bo'yicha xaridor yoki do'kon egasi so'rovi topilmadi (OQ 17). Foydalanilgan manbalarning ko'pi AQSh va sotuvchi (vendor) materiallari: dalil darajasi C.

### 2.1 Qamrab olingan ikki foydalanuvchi
| | Xaridor (tashrif buyuruvchi) | Do'kon egasi / menejeri |
|---|---|---|
| Asosiy vazifasi (GIPOTEZA) | Kerakli do'kon yoki xizmatni topish, qaysi qavatda ekanini bilish, ish vaqti va aksiyani oldindan bilish | Do'kon ma'lumotini (vaqt, telefon, aksiya) portalda dolzarb ushlash, xaridorni jalb qilish |
| Kundalik muammolar (GIPOTEZA) | Yo'lni topish, eskirgan ma'lumot, parking | Ma'lumotni yangilash uchun mall ma'muriga murojaat, aksiya e'lon qilish yo'li noaniq |
| Hozir qanday hal qiladi | FAKT (umumiy): onlayn qidiruv, mall veb-sayti, telefon; O'zbekistonda Telegram keng tarqalgan. Aniq xatti-harakat: TAXMIN | FAKT (AQSh/vendor): mall jamoasi tenantdan qo'lda ma'lumot yig'adi yoki tenant portal orqali yuboradi. O'zbekistonda: noma'lum |
| Raqamli mahsulotdan kutadigan natija (GIPOTEZA) | Do'konni 2–3 bosishda topish, to'g'ri ish vaqti, qayerda ekanini ko'rish | Ma'lumotni tez va o'zi (yoki oddiy yo'l bilan) yangilash, aksiyani ko'rsatish |

### 2.2 Ochiq manbalardagi FAKTLAR (dalil darajasi C, aksari AQSh)
Xaridorlar:
- Mall xaridorlari so'rovida navigatsiya muammosi (mall ichida yo'l topish) va parking tilga olingan; keng qamrovli so'rov, AQSh, eski ([Wharton](https://knowledge.wharton.upenn.edu/?p=7747), sana ko'rsatilmagan; [GlobeSt, 2009-01-15](https://www.globest.com/2009/01/15/malls-cause-malaise-without-unique-offerings)). O'zbekistonga ko'chirib bo'lmaydi.
- PlaceWise 2015: Minnatdorchilik kuni haftasida mall saytlariga 2,1 mln tashrif; xaridorlarning 80% i mobil qurilma bilan reja qilgan, tashrif buyuruvchilarning 21% bosh ma'lumot (ish vaqti, yo'nalish) ko'rgan, 10% katalog sahifasiga o'tgan ([ICSC, 2015-12-03](https://www.icsc.com/news-and-views/icsc-exchange/holiday-shoppers-research-on-mobile-devices-before-heading-to-mall-report)). AQSh, 2015.
- Dunyo bo'yicha so'rov: do'kon oldidan onlayn izlaganlarning 74% yaqin do'kon, joylashuv, ish vaqti, yo'nalish kabilarni izlagan ([Think with Google](https://thinkwithgoogle.com/data/global-online-purchase-data), sana ko'rsatilmagan).
- Mall veb-sayt vendori (Mall Maverick) ma'lumoti: xaridorlar mall ish vaqtini kechqurun va ertalab tekshiradi; Toronto yaqinidagi markazda chat so'rovlarining 11% soat 21:00 dan keyin kelgan ([ICSC maqolasi](https://www.icsc.com/news-and-views/icsc-exchange/your-malls-website-just-became-its-most-valuable-data-source), sana ko'rsatilmagan; vendor, C).
- Toshkent: Yandex Maps sharhlarida Tashkent City Mall dam olish va bayram kunlari gavjum deb, Riviera savdo markazida esa parking yetishmasligi tilga olingan ([TCM sharhlari](https://yandex.com/maps/org/tashkent_city_mall/18967724419/reviews/), [Riviera](https://yandex.com/navi/org/riviera/32317392850/reviews/), 2026-12-20 holatida ochilgan nusxa; alohida sharhlar, statistik emas).

Do'kon egalari va menejerlar:
- Mall veb-platformasi vendori yozishicha, tenant o'zgarishlari haftalik bo'lishi mumkin; sayt eskirsa katalogda yopilgan do'konlar va noto'g'ri ish vaqti qoladi ([Mall Maverick](https://www.mallmaverick.com/solutions/individual-shopping-centers), sana ko'rsatilmagan; vendor, C). Shu vendor tenantlardan ish vaqti, telefon va aksiyani "quvib yig'ish"ni mall jamoasi muammosi deb ataydi ([bosh sahifa](https://mallmaverick.com/)).
- Tenant o'zi yangilashi uchun portal va mall tomonidan tasdiqlash modeli keng tarqalgan ([Mall Maverick](https://www.mallmaverick.com/features/shopping-center-websites), [ICSC](https://www.icsc.com/news-and-views/icsc-exchange/back-to-digital-basics-marketing-for-retail-and-shopping-centers)). Vendor da'volari, C.
- Mall of America (vendor Mallcomm keysi): oldin 520 ga yaqin tenantga bosma varaq qo'lda yetkazilgan; vendor keysi ([Mallcomm](https://mallcommapp.com/?p=2020), sana ko'rsatilmagan, C).
- Simon yordam sahifasi: bir mallda bir nechta filiali bor tenant ma'lumotini yangilashda cheklov bo'lgan; do'konni katalogga qo'shish uchun mall marketing direktoriga murojaat kerak ([Simon](https://helpme.simon.com/hc/en-us/articles/360024589451-Issues-with-Retailers-with-Multiple-Locations-in-One-Mall), [Comparably](https://www.comparably.com/companies/simon-property-group/faqs)). Bu katta operatorning ichki jarayoni, bizga to'g'ridan-to'g'ri o'tmaydi.
- Xodim yetishmasligi tufayli ba'zi tenantlar ish vaqtini qisqartirgan ([ICSC](https://www.icsc.com/news-and-views/icsc-exchange/how-property-owners-and-managers-are-handling-inflation-labor-and-supply-ch?utm_id=CCT), AQSh, COVID davridan keyin).

O'zbekiston konteksti (FAKT, lekin manbalar o'zaro farq qiladi, 2.4 ga qarang):
- Telegram internet auditoriyasining 76% ini qamraydi, 25 mln foydalanuvchi ([UzDaily](https://www.uzdaily.uz/en/telegram-76-reach-youtube-no-1-e-commerce-on-the-rise-inside-uzbekistans-digital-landscape/), sana ko'rsatilmagan); Telegram qamrovi 88% ([Kursiv, 2025-04-10](https://kz.kursiv.media/en/2025-04-10/engk-yeri-digital-habits-why-kazakhstan-loves-whatsapp-and-uzbekistan-prefers-telegram/)); 70% o'zbeklar Telegramni afzal ko'radi ([CA Barometer](https://ca-barometer.org/en/publications/which-messaging-apps-are-popular-in-uzbekistan-kyrgyzstan-and-kazakhstan), sana ko'rsatilmagan).
- Foydalanuvchilarning 82% mobil internetni afzal ko'radi ([UzDaily](https://www.uzdaily.uz/en/telegram-76-reach-youtube-no-1-e-commerce-on-the-rise-inside-uzbekistans-digital-landscape/)). Bu mobil birinchi dizaynni qo'llab-quvvatlaydi (F7).

### 2.3 Eng muhim 5 muammo (har foydalanuvchi uchun, hammasi GIPOTEZA)
**Xaridor**
| # | Gipoteza | Qo'llab-quvvatlovchi dalil | Daraja | Bog'liq PRD |
|---|---|---|---|---|
| X1 | Kerakli do'konni va uning qavatini tez topish qiyin | AQSh so'rovlarida navigatsiya muammosi; Dostyk Plaza, Mall of İstanbul qavat yorlig'ini ko'rsatadi (T1) | C | F3, F4, F5 |
| X2 | Ish vaqti, telefon va aksiya ma'lumoti eskirgan yoki topilmaydi | Ish vaqtini onlayn izlash ko'p; vendor "eskirgan katalog" deydi | C | F5, F8 |
| X3 | Telefon orqali sayt qulay emas (sekin, xarita ishlamaydi) | Mobil internet afzalligi (UzDaily); mobil tajribani tekshirmadik | C/D | F7 |
| X4 | Aksiyalarni topish qiyin | Raqobatchilarda aksiya ko'pincha alohida bo'lim yoki yangilik (Dostyk, Toshkent City Mall'da ko'rinmadi) | C | F8 |
| X5 | Mall gavjum paytda reja qilish va parking qiyinligi | Sharhlarda gavjumlik va parking; bu portal MVP doirasida emas | C/D | MVP dan tashqari (OQ) |

**Do'kon egasi / menejer**
| # | Gipoteza | Qo'llab-quvvatlovchi dalil | Daraja | Bog'liq PRD |
|---|---|---|---|---|
| D1 | Ma'lumotni yangilash uchun ma'murga murojaat qilish sekin va noqulay | Vendor "tenantlarni quvish" va katalog eskirishini tasvirlaydi | C | F6, OQ 10 (MVPda admin boshqaradi) |
| D2 | Aksiyani o'zi e'lon qila olmaydi yoki yo'li noaniq | Self-serve tenant portallari keng tarqalgan (vendor) | C | F8, 2-bosqich |
| D3 | Do'kon ma'lumoti turli joyda (Telegram, Instagram, Yandex) tarqoq va mos emas | Telegram keng tarqalgan; o'zbek do'konlari haqida to'g'ridan-to'g'ri dalil yo'q | D | F5, OQ 4 |
| D4 | Portal foydasini (ko'rinish, kelgan xaridor) bilmaydi, shuning uchun ma'lumot yuklamaydi | Vendorlar analitikani sotadi; do'kon egasi manfaati haqida mustaqil dalil yo'q | D | MVPdan tashqari (analitika) |
| D5 | Mall boshqaruvi va tenant o'rtasida ma'lumot almashish qo'lda va bir martalik | Mallcomm keysi (qo'lda tarqatish) | C | OQ 4, OQ 10 |

### 2.4 Qarama-qarshi ma'lumotlar (alohida)
| Nima | Manba A | Manba B | Izoh |
|---|---|---|---|
| O'zbekistonda eng ommabop messenjer | Telegram: 76% ([UzDaily](https://www.uzdaily.uz/en/telegram-76-reach-youtube-no-1-e-commerce-on-the-rise-inside-uzbekistans-digital-landscape/)), 88% ([Kursiv, 2025](https://kz.kursiv.media/en/2025-04-10/engk-yeri-digital-habits-why-kazakhstan-loves-whatsapp-and-uzbekistan-prefers-telegram/)), 70% ([CA Barometer](https://ca-barometer.org/en/publications/which-messaging-apps-are-popular-in-uzbekistan-kyrgyzstan-and-kazakhstan)) | WhatsApp 2022 yilgi so'rovda uchdan ikki respondent ([Statista/Internews](https://WWW.STATISTA.COM/statistics/1403809/uzbekistan-most-popular-messengers/), 2022) | Turli yil, ta'rif va metodologiya. Telegram ustunligi 3 ta mustaqil manbada, lekin raqam aniq emas |
| Internet kirish ulushi | 87% ([UzDaily](https://www.uzdaily.uz/en/telegram-76-reach-youtube-no-1-e-commerce-on-the-rise-inside-uzbekistans-digital-landscape/)) | 89% ([DataReportal 2025](https://datareportal.com/reports/digital-2025-uzbekistan)); 99,3% (10 yosh va undan katta, [Stat.uz](https://stat.uz/en/press-center/news-of-committee/68714-zbekistonliklarning-99-3-foizi-telefondan-fojdalanadi-4), 2025) | Ta'rif va yosh guruhi farq qiladi. Qaysi biri to'g'ri ekanini aytib bo'lmaydi |

### 2.5 Ochiq savollar (OPEN_QUESTIONS.md ga kiritilgan)
- **OQ 17:** O'zbekiston savdo markazlari bo'yicha xaridor va do'kon egasi muammolari haqida ochiq manba topilmadi. Haqiqiy intervyu (5–7 kishi) o'tkaziladimi? Rejada "qo'shma" deyilgan, shuning uchun savollar tayyorlandi, lekin o'tkazish dasturchi qaroriga bog'liq.
- **OQ 18:** Telefonda real tekshiruv (OQ 15) X3 ni tekshirish uchun ham kerak.

### 2.6 Intervyu savollari (tayyor, o'tkazilmagan; tasdiqlash uchun)
**Qoida:** majburlama savol bermang ("xarita kerakmi?" emas), oxirgi real holatni so'rang, javobni yozib oling, o'zingiz taxmin qilmang. Har intervyu 15–20 daqiqa. Ism va telefon yig'ilmaydi.

*Xaridor (5–7 kishi, savdo markaziga oyiga kamida 1 marta boradiganlar):*
1. Oxirgi marta savdo markaziga qachon va nima uchun bordingiz? Aytib bering.
2. Borishdan oldin biror narsani qidirdingizmi? Nimani, qayerda (Telegram, Google, Yandex, mall sayti)?
3. Aniq bir do'konni qidirgan paytingizni eslang. Qanday topdingiz? Qancha vaqt ketdi?
4. Ichkarida adashib qolgan yoki do'konni topa olmagan paytingiz bo'ldimi? Nima qildingiz?
5. Do'konning ish vaqti yoki telefoni noto'g'ri chiqqan paytingiz bo'ldimi?
6. Aksiya va chegirmalar haqida qayerdan bilasiz?
7. Mall saytini yoki ilovasini ochganmisiz? Nima yoqmadi yoki yoqdi?
8. Telefonda sayt ochganda qanday muammo chiqqan (sekin, kichik yozuv, xarita)?
9. Do'konga qo'ng'iroq qilasizmi yoki Telegramda yozasizmi? Qaysi biri qulay?
10. Agar bitta narsani yaxshilash mumkin bo'lsa, nimani tanlardingiz?

*Do'kon egasi / menejer (5–7 kishi, mall ichida do'koni bor):*
1. Do'koningiz haqidagi ma'lumot (ish vaqti, telefon, aksiya) hozir qayerlarda turadi?
2. Oxirgi marta ma'lumotni o'zgartirganingizda nima qildingiz? Kimga murojaat qildingiz? Qancha vaqt ketdi?
3. Mall ma'muriyati bilan ma'lumot almashish qanday amalga oshadi (telefon, Telegram, qog'oz)?
4. Mall saytida yoki xaritasida do'koningizni topib ko'rganmisiz? Ma'lumot to'g'rimi?
5. Aksiya yoki yangi kolleksiyani qanday e'lon qilasiz? Mall bu aksiyani ko'rsatadimi?
6. Xaridorlar sizdan nimani tez-tez so'raydi (yo'l, ish vaqti, narx)?
7. Ma'lumotni o'zingiz yangilay olsangiz, kim qiladi va qanchalik tez-tez?
8. Telefonda qilish qulaymi, kompyuterdami?
9. Portaldan qanday natija kutardingiz va qaysi natija sizni ishontiradi (xaridor soni, qo'ng'iroq)?
10. Sizga qaysi biri muhimroq: tez yangilash, katta ko'rinish yoki arzonlik?

*Mall administratori / menejeri (1–2 kishi, agar mumkin bo'lsa):* tenantlar ma'lumotini kim va qanday yig'adi; qancha tenant bor va qanchasi ma'lumot yuboradi; kim yangilaydi; nima uchun hozirgi sayt yoki katalog yetarli emas.

### 2.7 Natija tasnifi
- **Fakt:** 2.2 va 2.4 dagi manbali ma'lumotlar (AQSh va vendor materiallari, O'zbekiston umumiy raqamlari).
- **Gipoteza:** 2.1 va 2.3 dagi barcha muammolar.
- **Tasdiqlash yo'li:** 2.6 dagi intervyu va OQ 15 dagi telefonda tekshiruv.

## 3. Smart mall va digital mall yechimlari (T3)

> Tekshirildi: 2026-12-20. 5 ta qidiruv, sahifalarni to'liq ochmasdan qidiruv matnlari bo'yicha. Sotuvchi (vendor) da'volari alohida belgilangan (daraja C) va mustaqil dalil sifatida olinmaydi. Narxi topilmagan joyga `Unknown` yozilgan. Hech qanday narx so'rovi yuborilmagan, pullik xizmat sinalmagan.

### 3.1 Ta'riflar
| Atama | Manbadagi ma'no | Manba |
|---|---|---|
| Smart shopping mall | IoT qurilmalari orqali ma'lumot yig'ish, qurilmalarni masofadan boshqarish; xizmatlar: indoor navigatsiya, aktivlarni kuzatish. FAKT, xalqaro standart (A) | [ITU-T Y.4123](https://itu.int/dms_pubrec/itu-t/rec/y/T-REC-Y.4123-202201-I!!SUM-HTM-E.htm), 2022-01 |
| Smart mall (amaliy tavsif) | IoT, AI, katta ma'lumot; aqlli parking, yoritish, xavfsizlik; raqamli xaritalar. Ko'chmas mulk kompaniyasi blogi, C | [Brigade, 2025-01-27](https://www.brigadegroup.com/blog/retail/how-technology-is-transforming-mall-shopping) |
| Connected mall | Wi-Fi ma'lumoti bilan oqim va xatti-harakat tahlili (konsalting) | [Deloitte](https://www.deloitte.com/ca/en/Industries/consumer/perspectives/connected-mall-of-the-future.html), sana ko'rsatilmagan |
| Smart services (akademik) | Raqamli xizmat jismoniy savdoni kuchaytiradi | [Springer, 2023](https://link.springer.com/10.1007/s12525-023-00666-z) |
| Digital mall | Rasmiy ta'rif topilmadi. Sotuvchi tavsifi: mall operatorlariga jismoniy mavjudligini onlayn olib chiqish platformasi (C) | [Fynd](https://www.fynd.com/solutions/mall-commerce-website-builder) |

**Ish ta'rifi (FIKR, loyiha uchun):** darajalar. 1) raqamli katalog va xarita (veb), 2) mobil ilova va loyalti, QR yo'l topish, 3) IoT, analitika, joylashuv sensorlari, 4) onlayn marketplace. MVP faqat 1-daraja.

### 3.2 Yechimlar jadvali
| Yechim | Nima qiladi | Nima kerak | Narx / bepul limit | Dalil | MVPga mosligi (FIKR) |
|---|---|---|---|---|---|
| Veb katalog + qidiruv | Do'kon, aksiya, tadbirlarni topish | Ma'lumotlar bazasi, admin | Biz o'zimiz quramiz; hosting limiti T4 da | Mappedin kabi sotuvchilar qidiruvni asosiy funksiya deb ataydi (C) | **MVP** (F2, F3, F5) |
| Interaktiv qavat xaritasi (veb, ilovasiz) | Do'kon bo'yicha qidirish, xaritada ko'rish | Qavat sxemasi (OQ 2), kodli yoki tayyor xizmat | ExpoFP: **bepul paket** bor, lekin cheklov: pastki qismda ExpoFP reklamasi, **100 tagacha POI**, cheklangan yordam ([rasmiy sahifa](https://expofp.com/pages/free-package)); pullik "DIY" $149/oy dan ([narxlar](https://expofp.com/pages/pricing), [taqqoslash sahifasi](https://expofp.com/compare/expofp-vs-oneplan), sotuvchi o'zi yozgan). Mappedin narxi: `Unknown` (ochiq narx topilmadi) | Mall uchun alohida sahifa bor ([ExpoFP malls](https://expofp.com/shopping-center-floor-plans)); asosiy mahsulot ko'rgazma xaritasi (C) | **MVP** (F4), o'zimiz yoki bepul paket; qaror T4 va Faza 3 da |
| Ochiq manbali xarita kutubxonasi | Qavat xaritasini o'zimiz chizish | Dasturlash vaqti, SVG yoki GeoJSON sxema | Bepul. Leaflet: ochiq kod, ~40 KB ([leafletjs.com](https://leafletjs.com/)). Ko'p qavat uchun `leaflet-indoor` plagini ([GitHub](https://github.com/digitaltom/leaflet-indoor/blob/master/README.md), qo'llab-quvvatlash holati tekshirilmadi); OSM indoor muharrirlari ([OsmInEdit](https://wiki.openstreetmap.org/wiki/OsmInEdit)) | Dasturchi amaliyotiga tayanadi, rasmiy hujjat va kod mavjud (A, mavjudligi uchun) | **MVP** nomzod (T4.1 da chuqurroq) |
| QR-kod yo'l topish | Do'kon yoki zonadagi QR dan xaritaga o'tish | Chop etilgan QR belgilar | Past narx ([Sakman va boshq., 2023](https://digitalcollection.zhaw.ch/bitstream/11475/29552/3/2023_Sakman-etal_Indoor-navigation-for-personalised-shopping_ICSBT_AAM.pdf)). Cheklov: QR bilan yo'l topishda ko'p QR kerak ([PMC, 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6907256/table/Tab10)) | Akademik (B, kichik tajribalar, mall emas) | 2-bosqich (MVP dan keyin) |
| BLE signal maxsus qurilma (beacon) | Telefon joylashuvini aniqlash | Mall bo'ylab qurilmalar va ilova | Narx "o'rta", aniqlik "o'rta-yaxshi" ([Sakman, 2023](https://digitalcollection.zhaw.ch/bitstream/11475/29552/3/2023_Sakman-etal_Indoor-navigation-for-personalised-shopping_ICSBT_AAM.pdf)); yangi hudud uchun yangi beacon kerak ([Springer, 2019](https://link.springer.com/doi/10.1186/s12942-019-0193-9)) | Akademik (B) | 3-bosqich / byudjetga sig'maydi (qurilmalar) |
| UWB, kamera kuzatuvi | Aniq joylashuv va oqim | Maxsus uskuna | Narx "yuqori" ([Sakman, 2023](https://digitalcollection.zhaw.ch/bitstream/11475/29552/3/2023_Sakman-etal_Indoor-navigation-for-personalised-shopping_ICSBT_AAM.pdf)); kamera haqida maxfiylik bahslari tilga olingan | Akademik (B) | Byudjetga sig'maydi |
| Mobil ilova + loyalti | Aksiya, ball, check-in | Ilova, CRM, to'lov tizimi bilan integratsiya | `Unknown` (sotuvchi narxi ochiq emas) | Esas (Turkiya, SAS keysi): loyalti a'zolari 350 000 (≈ tashrif buyuruvchilarning 30% i), 11 oydan keyin 205 000 faol foydalanuvchi ([SAS](https://www.sas.com/zh_tw/customers/esas.html), sotuvchi keysi, C); PARCO (Yaponiya) ilovasi bo'yicha tadqiqot: ilova bilan faollik xarid xulq-atvoriga sezilarli ta'sir qilgan ([Spiegel, 2018](https://spiegel.medill.northwestern.edu/wp-content/uploads/sites/2/2021/04/nw_parco-retail_ebook_mar2018_pv4.pdf), B/C) | 3-bosqich (bot va tenant kabineti MVP dan tashqarida, CONFIRMED) |
| IoT va Wi-Fi analitika | Oqim, vaqt, xatti-harakat | Sensorlar, Wi-Fi ma'lumoti | `Unknown` | Deloitte, sotuvchi (Wirepas) materiallari: "mall ijarasini oqim ma'lumoti bilan asoslash" ([Wirepas](https://www.wirepas.com/news-and-more/smart-shopping-malls-thrill-visitors-and-drive-profit/)) (C) | MVP dan tashqari (analitika CONFIRMED tashqarida) |
| AI chatbot (FAQ) | Ish vaqti, yo'nalish savollari | Bilim bazasi, model | `Unknown` | Mall veb-sayt vendori sayt va chatbot orqali so'rovlarni qabul qilishini yozadi ([ICSC](https://www.icsc.com/news-and-views/icsc-exchange/your-malls-website-just-became-its-most-valuable-data-source), C) | Kelajak (PRD da AI yo'q) |
| Onlayn marketplace | Mahsulot sotish | To'lov, logistika | Murakkab | Sotuvchi platformalar bor (C) | MVP dan tashqari (CONFIRMED) |

### 3.3 Qarama-qarshi ma'lumotlar
| Nima | Manba A | Manba B | Izoh |
|---|---|---|---|
| ExpoFP bepul paketi | Rasmiy sahifa: bepul paket bor, 100 POI limit ([expofp.com](https://expofp.com/pages/free-package)) | Uchinchi tomon katalogi: "bepul reja ko'rsatilmagan" ([positioniseverything](https://www.positioniseverything.net/tools/expofp/), 2026-09-28) | Rasmiy manba ishonchliroq (A), lekin shartlar (tijorat mall uchun, ToS) o'qilmagan (OQ 19) |
| Joylashuv aniqligi: BLE va kompyuter ko'rishi | Kompyuter ko'rishi BLE dan yaxshi chiqdi ([Kunhoth va boshq., 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6907256)) | BLE "o'rta-yaxshi" ([Sakman, 2023](https://digitalcollection.zhaw.ch/bitstream/11475/29552/3/2023_Sakman-etal_Indoor-navigation-for-personalised-shopping_ICSBT_AAM.pdf)) | Kontekst boshqa: birinchisi ko'zi ojizlar uchun kichik tajriba. MVP ga ta'sir qilmaydi |

### 3.4 MVP funksiyalariga qanday bog'lanadi (FIKR)
- F2, F3, F5 (katalog, qidiruv, kartochka) va F4 (xarita) 1-darajaga kiradi: qo'shimcha uskuna va to'lov kerak emas.
- 2–4 darajalar (QR, BLE, ilova, analitika, marketplace) MVP va $5 byudjetdan tashqari. Faqat "kelajakdagi imkoniyat" sifatida PRD ga taklif.
- Eng katta noaniqlik: xarita uchun tayyor xizmat (bepul paket) yoki o'zimiz chizish. Qaror T4.1 va Faza 3 da.

### 3.5 Ochiq savollar (OPEN_QUESTIONS.md ga kiritilgan)
- **OQ 19:** ExpoFP bepul paketi tijorat mall uchun ruxsatmi va ma'lumot qayerda saqlanadi? Foydalanish shartlari o'qilmadi. Bundan tashqari, boshqa sotuvchi (Mappedin) narxlari ochiq emas va so'rov yuborilmagan (ruxsat yo'q).
- **OQ 20:** "Digital mall" ta'rifi rasmiy emas. Mijoz bu atamani qanday tushunadi? (OQ 7 "to'lov moslashgan" va "turetskiy" bilan birga so'rash mumkin.)

## 4. Texnologik va funksional taqqoslash (T4)

> **Holat: asosiy qismi tayyor (Sessiya B, 1- va 2-qism), tekshirildi 2026-12-20.** Bu bo'limda tavsiya yo'q, faqat taqqoslash. Hosting limitlari tez o'zgaradi: har satrda manba sanasi bor, Faza 3 oldidan qayta tekshiriladi. **Hali ko'rilmagan:** Laravel, FastAPI va boshqa stacklar; rasm formatlari (WebP, AVIF) qo'llab-quvvatlashi; Fly.io; xarita prototipi (4.1). Narxi topilmaganlar `Unknown`.

### 4.0 Funksional taqqoslash: PRD F1–F11 va raqobatchilar (T1 KUZATUV asosida)
Raqamlar "nusxada ko'ringan" degani, "yo'q" degani emas (JavaScript ko'rinmagan, 1.-bo'limga qarang). Dalil darajasi A (KUZATUV, 2026-12-20), lekin to'liq emas.

| PRD | Funksiya | 5 saytdan nechtasida ko'rindi | Izoh |
|---|---|---|---|
| F2 | Do'kon katalogi va toifalar | 5/5 (havola yoki ro'yxat) | Katalog URL lari hammasida bor |
| F3 | Qidiruv | 1/5 (Dubai Mall: qidiruv paneli); 4/5 faqat havola yoki ikonka | TCM `/search` havolasi, Dostyk ko'rinmadi |
| F4 | Interaktiv xarita | Dubai Mall: ichki xarita va xarita sahifasi; TCM, MOE, MOI: sahifa havolasi, ichi nusxada ko'rinmadi; Dostyk: do'konga alohida sxema | Aniq son aytib bo'lmaydi (OQ 15) |
| F4 | Qavat bo'yicha ko'rsatish | Qavat yorlig'i: Dostyk, MOI; filtr: hech qaysida ko'rinmadi | |
| F5 | Do'kon kartasi | Cheklangan: nom va qavat (Dostyk), nom, tavsif (Dubai tanlanganlar), nom va joy (MOI) | To'liq maydonlar ko'rinmadi |
| F8 | Aksiyalar | Alohida URL: Dubai, MOE, MOI (3/5); yangiliklar ichida: Dostyk (1/5); ko'rinmadi: TCM | |
| F10 | Ko'p tillik | 3 va undan ko'p til: TCM (UZ, RU, EN), Dostyk (RU, KZ, EN), Dubai (EN, AR, FR, DE). O'zbek tili faqat TCM da | |
| Boshqa | Mobil ilova | 3/5: Dubai, MOE, MOI | MVP ga kirmaydi (CONFIRMED) |

### 4.1 Xarita usullari
Yechimlar (ExpoFP bepul paketi, Leaflet, SVG o'zimiz) 3.2 jadvalda. Bu qismda amaliy tekshiruv (prototip) hali yo'q. **Ochiq:** ko'p qavatli SVG yoki Leaflet bilan mobilda siljitish (pan/zoom), do'kon va zona bog'lash, demo qavat sxemasi (OQ 2). Tekshirish usuli: kichik prototip yoki ochiq misollarni ko'rish, T4 keyingi qadam.

### 4.2 Hosting variantlari (faqat bepul qatlam; dalil: rasmiy hujjat, A)
| Xizmat | Bepul qatlam cheklovlari | Muhim ogohlantirish | Manba (sana) |
|---|---|---|---|
| Vercel Hobby | Bepul | **Faqat shaxsiy, notijorat foydalanish**; tijorat uchun Pro (boshqa to'lov), limitdan oshsa Hobby to'xtatilishi mumkin | [Hobby](https://vercel.com/docs/plans/hobby) (yangilangan 2026-09-14, 2026-11-12), [Fair use](https://vercel.com/docs/limits/fair-use-guidelines) (2026-07-29) |
| Render (bepul web xizmat) | 750 bepul soat/oy; 15 daqiqa trafik bo'lmasa to'xtaydi, qayta ishga tushishi taxminan 1 daqiqa; fayl tizimi doimiy emas (yuklangan rasmlar redeploy, restart va to'xtashda yo'qoladi); Postgres bepul 1 GB, **30 kunda tugaydi**; rollback faqat oxirgi 2 deploy gacha | Rasmni serverda saqlash mumkin emas (tashqi saqlash kerak) | [Render free](https://render.com/docs/free), [spin-down](https://docs.render.com/free), [30 kun](https://render.com/changelog/free-postgresql-instances-now-expire-after-30-days-previously-90.md) (2024-05-20 dan) |
| Supabase (Free) | 500 MB baza (loyihaga), 2 faol loyiha, 1 GB fayl, 5 GB trafik; **1 hafta faol bo'lmasa loyiha pauza qilinadi** | Demo uzoq vaqt ochilmasa to'xtaydi | [Pricing](https://supabase.com/pricing), [KB 2026-10-27](https://supabase.com/kb/faqs/platform/free-project-pausing) |
| Cloudflare Pages (Free) | Cheksiz statik so'rov va trafik; 500 build/oy; saytda 20 000 fayl; bitta fayl 25 MiB; 100 custom domen | Faqat statik sayt; server qismi alohida kerak | [Limits](https://developers.cloudflare.com/pages/platform/limits) (yangilangan 2026-08-26), [Pages](https://pages.cloudflare.com/) |

**Qarama-qarshi:** Render bepul Postgres bo'yicha uchinchi tomon blog "256 MB, 90 kun" deydi ([dev.to](https://dev.to/build996/render-free-hosting-review-2026-deploy-web-apps-databases-and-cron-jobs-for-free-b39)), rasmiy hujjat esa "1 GB, 30 kun" ([docs](https://render.com/docs/free)); changelog 30 kunga o'zgarish sanasini beradi. Rasmiy manba ishonchli (A).

**Muhim izoh (FIKR emas, manbali):** Vercel Hobby tijorat foydalanishni taqiqlaydi. Real mijoz uchun ishlatiladigan sayt uchun bu bepul qatlam to'g'ri kelmasligi mumkin. Portfolio demosi uchun ham "notijorat" ta'rifi Vercel tomonidan aniq emas (OQ 22).

### 4.3 Admin panel
- **Django admin:** modellardan avtomatik "model-markazli" interfeys beradi, ishonchli foydalanuvchilar kontentni boshqaradi ([Django hujjati](https://docs.djangoproject.com/en/dev/ref/contrib/admin)). Hujjatda aytilishicha, admin ichki boshqaruv vositasi sifatida mo'ljallangan, butun front end uni asosida qurilmaydi ([hujjat, eski versiya](https://docs.djangoproject.com/en/1.10//ref/contrib/admin/)). Bu F9 (minimal admin) uchun mos nomzod, lekin faqat Django tanlansa.
- Boshqa variantlar (qo'lda yozilgan admin, Supabase dashboard, headless CMS) **hali tekshirilmagan**.

### 4.4 Tezlik
- PageSpeed Insights chegaralari (real foydalanuvchi): LCP yaxshi 2500 ms gacha, FCP 1800 ms, CLS 0,1, INP 200 ms; TTFB (tajribaviy) 800 ms ([Google, PSI](https://developers.google.com/speed/docs/insights/about)). Bu raqamlar PRD dagi tezlik talabini aniq o'lchash uchun asos bo'ladi.
- Lighthouse bahosi LCP, TBT, CLS va boshqa metrikalarning og'irlikli o'rtachasi (v10: TBT 30%, LCP 25%, CLS 25%, FCP 10%, Speed Index 10%) ([Chrome](https://developer.chrome.com/docs/lighthouse/performance/performance-scoring.md.txt)). Render bepul xizmatidagi ~1 daqiqalik "uyg'onish" birinchi so'rovda bu ko'rsatkichlarga zarar berishi mumkin (TAXMIN, o'lchanmagan).

### 4.5 Til va matn (o'zbek lotin) va rasm litsenziyasi
- **Oʻ va Gʻ:** Unicode da oldindan tayyor belgi yo'q, ular O/G + U+02BB (MODIFIER LETTER TURNED COMMA) ketma-ketligi; U+02BB to'g'ri variant deb ko'rsatilgan, lekin amalda `'` (U+0027) va U+2018 ko'p ishlatiladi ([Wikipedia: Gʻ](https://en.wikipedia.org/wiki/G%CA%BB) olingan 2026-10-22; [Wikipedia: Oʻ](https://en.wikipedia.org/wiki/O%CA%BB)). Bu qidiruvda `o'`, `oʻ`, `o‘` va `o`ʻ` bir xil topilishi uchun matnni normallashtirish (alohida yozilish shakllarini bir turga keltirish) kerakligini ko'rsatadi (FIKR).
- **Alifbo islohoti:** parlament lotin alifbosidagi to'rt harfni o'zgartirishni ma'qulladi ([UzDaily](https://www.uzdaily.uz/en/uzbek-parliament-approves-changing-four-letters-of-latin-alphabet/), sana ko'rsatilmagan); yangi alifboda sh, ch, oʻ, gʻ o'rniga Ş, Ç, Ö, Ğ ([gov.uz](https://gov.uz/en/nurota/pages/yangilangan-alifbo)). Qaysi alifbo qachondan kuchga kirishi aniqlanmadi (OQ 22). MVP matnlari va qidiruvi shunga bog'liq bo'lishi mumkin.
- **Demo rasmlar (Unsplash):** barcha rasmlar tijorat va notijorat uchun bepul, ruxsat va muallifni ko'rsatish shart emas ([Unsplash license](https://unsplash.com/license)). Cheklov: o'zgartirmasdan sotib bo'lmaydi, raqobatchi xizmat uchun yig'ib bo'lmaydi ([litsenziya nusxasi](https://huggingface.co/datasets/dmarx/corgi-small/blame/main/LICENSE)). Creative Commons yozishicha, Unsplash API qoidalari ko'rsatishni talab qiladi ([CC](https://creativecommons.org/?p=53092)). Rasmda tanilgan odam yoki brend bo'lsa, alohida tekshirish kerak (tekshirilmagan).

### 4.7 Qo'shimcha hostinglar (bepul qatlam; rasmiy hujjatlar)
| Xizmat | Bepul qatlam | Ogohlantirish | Manba |
|---|---|---|---|
| Netlify Free | $0, oyiga 300 kredit, bitta jamoa egasi; custom domen SSL bilan; deploy previews cheksiz | Kredit tugasa nima bo'lishi va tijorat foydalanish bo'yicha **rasmiy shartlar o'qilmadi** (OQ 23). Uchinchi tomon blogi (C) tijoratga ruxsat deydi | [Netlify pricing](https://netlify.com/pricing.md), [changelog](https://www.netlify.com/changelog/netlify-pricing-update-introducing-credit-based-plans/); kredit tizimi 2025-09-04 dan yangi akkauntlar uchun |
| Railway Free | Karta talab qilinmaydi; xizmat bo'sh turganda uxlaydi; yangi akkaunt uchun 30 kunlik sinov va bir martalik $5 | Bepul reja oylik krediti **hujjatlarda har xil**: $1 yoki $5; Hobby $5/oy (butun $5 byudjetni egallaydi, ruxsatsiz mumkin emas) | [Free plan](https://docs.railway.com/pricing/free-plan), [Free trial](https://docs.railway.com/pricing/free-trial), [Pricing](https://railway.com/pricing) |

**Qarama-qarshi (Railway):** bir hujjat bepul reja uchun "oyiga $1" ([free-plan](https://docs.railway.com/pricing/free-plan)), boshqasi "oyiga $5" deydi ([free-trial](https://docs.railway.com/pricing/free-trial), [pricing.md](https://railway.com/pricing.md)). Qaysi biri hozirgi ekani noma'lum. Faza 3 da qayta tekshiriladi.

### 4.8 Stack variantlari (faqat 2 ta, ikkalasi ham rasmiy manbadan)
| Mezon | Next.js (React) | Django (Python) |
|---|---|---|
| Nima | React asosidagi full-stack veb framework ([Next.js docs](https://nextjs.org/docs), yangilangan 2026-05-13) | "Batareyalar kiritilgan" framework: autentifikatsiya, kontent boshqaruvi (admin), sayt xaritasi va boshqalar tayyor ([Django](https://djangoproject.com/start/overview/)) |
| Admin panel | Alohida yoziladi yoki tayyor CMS ulanadi (tekshirilmagan) | Tayyor admin, modellardan avtomatik (4.3) |
| Rasm optimizatsiyasi | Image komponenti rasmni o'lchamlaydi, siqadi va kechiktirib yuklaydi ([Hostinger, C](https://www.hostinger.com/in/tutorials/?p=131914)) | Alohida kutubxona yoki qo'lda sozlash (tekshirilmagan) |
| Hosting bilan bog'liqlik | Vercel (Hobby: notijorat) bilan eng yaxshi mos deb ta'riflanadi ([dev.to, C](https://dev.to/devtoolpicks/best-netlify-alternatives-for-indie-hackers-in-2026-ceo)); boshqa hostingda ham ishlashi mumkin (tekshirilmagan) | Python serveri kerak (Render, Railway; statik hostingda ishlamaydi) |
| Dasturchi uchun o'rganish hajmi | **Aniqlanmagan.** Bu dasturchining mavjud ko'nikmasiga bog'liq (Faza 3 savoli) | Xuddi shunday |
| Xavfsizlik | Django: CSRF, XSS, SQL in'ektsiyadan himoya ko'rsatilgan ([MDN tavsifi, C](https://docs.appseed.us/what-is/django)); Next.js uchun tekshirilmagan | |

Bu jadval stack **tanlamaydi**. Faza 3 uchun qaror omillari: dasturchi ko'nikmasi, admin kerakligi, hosting (4.2, 4.7), $5 byudjet.

### 4.9 Rasm yuklash tezligi (lazy loading)
- `loading="lazy"` faqat ekrandan tashqaridagi rasmlarga ishlatiladi; ekrandagi rasm uchun qo'llansa sekinlashadi. `width` va `height` berilsa, sahifa siljimaydi (CLS) ([web.dev](https://web.dev/articles/lazy-loading-images), [eski maqola](https://web.dev/lazy-loading/)). Qo'llab-quvvatlamagan brauzerda atribut e'tiborsiz qoladi va rasm odatdagidek yuklanadi ([web.dev](https://web.dev/lazy-loading-images)).
- **Qarama-qarshi:** web.dev maqolasi Safari 15.4, Firefox 75 beradi ([web.dev](https://web.dev/articles/lazy-loading-images)); caniuse Safari 15.4–16.3 "default o'chirilgan", 16.4 dan "qo'llab-quvvatlanadi", Firefox 75–120 "qisman", 121 dan "to'liq" deydi ([caniuse](https://caniuse.com/loading-lazy-attr)); web-platform-dx: Firefox 121 (2023-12-19) dan keng mavjud ([explorer](https://web-platform-dx.github.io/web-features-explorer/features/loading-lazy)). Eski telefonlar uchun fallback yetarli (rasm baribir yuklanadi).
- WebP va AVIF qo'llab-quvvatlashi **tekshirilmadi**.

### 4.10 Havolalar: telefon va Telegram
- Telefon: `tel:` sxemasi, raqam xalqaro formatda (`+`, davlat kodi, raqam) ([web.dev click-to-call](https://web.dev/articles/click-to-call)). Standart: [RFC 3966](https://www.rfc-editor.org/rfc/rfc3966). Toshkent City Mall saytida telefon `+998 ...` ko'rinishida ko'rsatilgan (T1).
- Telegram: ommaviy foydalanuvchi, guruh yoki kanalga `https://t.me/<username>` havola ([Telegram: deep links](https://core.telegram.org/api/links)); botga `https://t.me/<bot_username>` ([Telegram: bots](https://core.telegram.org/bots/features)). `tg://` havolalar brauzerda ishlamaydi, faqat Telegram muhitida ([Umnico, C](https://umnico.com/blog/telegram-link-generator/)): saytda `t.me` ishlatish ma'qul (FIKR). Telefon raqami bilan `t.me` havolasi haqida: tekshirilmadi.

### 4.11 Admin xavfsizligi (2FA siz MVP uchun)
- OWASP A07:2025 bo'yicha: brute force va avtomatlashtirilgan hujumlar tez bloklanmasa, bu zaiflik; noto'g'ri urinishlarni cheklash yoki kechiktirish, urinishlarni jurnalga yozish; standart (default) admin parollari bo'lmasligi kerak ([OWASP A07:2025](https://owasp.org/Top10/2025/A07%5F2025-Authentication%5FFailures/), [A07:2021](https://owasp.org/Top10/2021/A07_2021-Identification_and_Authentication_Failures), [A02:2017](https://owasp.org/www-project-top-ten/2017/A2_2017-Broken_Authentication.html)). MFA "imkon bo'lsa" tavsiya qilinadi, lekin MVP da 2FA kiritilmaydi (CONFIRMED tashqarida), shuning uchun tezlik cheklovi, kuchli parol va parolni to'g'ri xeshlash (hash) kerak.
- ASVS 2.2.1: avtomatlashtirishga qarshi nazorat (rate limiting, vaqtinchalik bloklash, CAPTCHA, kechikishlar) ([OWASP ASVS](https://github.com/OWASP/ASVS/blob/v4.0.2/4.0/en/0x11-V2-Authentication.md)).
- OWASP bo'yicha parolni xeshlash: Argon2id, kamida 19 MiB xotira, 2 iteratsiya, 1 parallellik; parol uzunligi chegarasi kamida 64 belgi ([ikkilamchi manba, C](https://www.positioniseverything.net/a-practical-guide-to-secure-authentication-for-developers/); asl OWASP varag'i: [Authentication](https://cheatsheetseries.owasp.org/cheatsheets/Authentication%5FCheat%5FSheet.html)). Aniq raqamlar Faza 3 da asl OWASP varag'idan qayta tekshiriladi.
- Bu loyiha qoidalariga mos: AGENTS.md "rate limiting har bir foydalanuvchi formasi uchun" talab qiladi.

### 4.6 Ochiq savollar (OPEN_QUESTIONS.md ga kiritilgan)
- **OQ 23:** Netlify Free tijorat foydalanishga ruxsat beradimi va kredit tugasa nima bo'ladi? Rasmiy shartlar o'qilmadi.
- **OQ 22:** (a) Vercel Hobby "notijorat" ta'rifi portfolio demosiga to'g'ri keladimi? (b) O'zbek lotin alifbosi islohoti qachon kuchga kiradi va MVP matn va qidiruvi qaysi alifboda bo'ladi?

## 5. MVP funksiyalarini dalillar bilan baholash (T5)

> **Holat: dasturchi tasdiqladi (2026-12-20 19:02), PRD ga hali kiritilmagan. P1–P8 hozircha taklif.** Yangi qidiruv qilinmadi: faqat PRD v0.1 va 1–4-bo'limlar ishlatildi (2026-12-20).

### 5.0 Usul va cheklovlar
- **Baho shkalasi (1–5) FIKR**, ya'ni mening subyektiv bahom, fakt emas. Dalil darajasi (A–D) alohida ustunda. Dasturchi o'zgartirishi mumkin.
- **Xaridor qiymati:** T2 dagi X1–X5 gipotezalari va 4.0 dagi bozor kuzatuvi bo'yicha. **Biznes foydasi:** buyurtmachi so'zlari (PRD, TZ) va vendor da'volari bo'yicha. O'zbekiston bo'yicha o'lchangan ma'lumot yo'q (OQ 17), shuning uchun bu ustun asosan C/D.
- **Murakkablik 1–5 (5 = eng qiyin), kun hisoblanmadi:** stack va dasturchi tezligi Faza 3 da aniqlanadi. Muddat 1–2 hafta (PRD, xavf 3).
- **Xarajat:** tavsiya etilgan hamma funksiya bepul vositalar bilan qilinadi (4.2, 4.7); $5 byudjetga tegmaydi. Faqat hosting noaniq: OQ 22 (Vercel Hobby), OQ 23 (Netlify, Railway), narxi `Unknown`.
- **MoSCoW qoidasi:** *Must* = usiz MVP maqsadi (do'konni topish va ko'rish) bajarilmaydi, yoki buyurtmachi tasdiqlagan va arzon. *Should* = muhim, lekin vaqt qolsa. *Could* = keyingi versiyada. *Won't* = hozircha kiritilmaydi.
- **ID tuzatish:** 3.2, 3.4 va 4.0, 2.3 jadvallarida F4/F5/F6 raqamlari PRD ga mos emas edi (xarita F4, kartochka F5, admin F6). Shu faylda tuzatildi.

### 5.1 Baholash jadvali (PRD F1–F11)
| PRD | Funksiya | Xaridor | Biznes | Murakkab. | Dalil | PRD da hozir | **Taklif** |
|---|---|---|---|---|---|---|---|
| F1 | Bosh sahifa | 4 | 4 | 2 | C (ish vaqti va manzil izlash), A (5/5 saytda bor) | Must | **Must** |
| F2 | Katalog va kategoriyalar | 5 | 4 | 2 | A (5/5 da katalog URL lari), C | Must | **Must** |
| F3a | Qidiruv: nom va kategoriya | 5 | 4 | 2–3 | C (X1), A (Unicode, 4.5) | Must | **Must** (o'/g' normallashtirish bilan) |
| F3b | Qidiruvda qavat filtri | 2 | 2 | 2 | D (hech qaysi saytda ko'rinmadi) | ASSUMPTION | **Could** |
| F4a | Xarita: qavat tanlash, do'kon zonasi bosiladi, tanlangani ajratiladi | 5 | 4 | 5 | C (X1); bozor: 1/5 aniq ko'rindi, qolgani noaniq (OQ 15) | Must | **Must** (kichik hajmda, 5.2) |
| F4b | Xarita: masshtab (zoom) | 3 | 2 | 3 | D (mobil pan/zoom tekshirilmagan, 4.1) | Must (F4 ichida) | **Should** |
| F5a | Kartochka: nom, kategoriya, qavat, joy, tavsif | 5 | 4 | 2 | A (Dostyk, MOI qavat yorlig'i), C | Must | **Must** |
| F5b | Aloqa: `tel:` va `t.me` havola | 4 | 4 | 1 | A (RFC 3966, Telegram hujjati), C (Telegram ulushi 70–88%) | Must | **Must** |
| F5c | 1 ta asosiy rasm | 3 | 4 | 2 | OQ 11 (dasturchi qarori); lazy loading A | Must | **Must** |
| F5d | Bir nechta rasm (galereya) | 2 | 3 | 2 | D | Must (F5 ichida) | **Could** |
| F6a | Admin: kirish (parol, urinish cheklovi) | 1 | 5 | 2 | A (OWASP A07, AGENTS.md qoidasi) | Must | **Must** |
| F6b | Admin: do'kon CRUD + qavat/zonaga bog'lash | 3 (ma'lumot yangiligi) | 5 | 3 | C (D1, X2), A (Django admin misoli) | Must | **Must** |
| F6c | Admin: rasm yuklash | 2 | 3 | 3 | A (xavf: 4.11) | Must | **Must** (1 rasm bilan; cheklov: tur va hajm) |
| F6d | Admin: aksiyalar CRUD | 3 | 4 | 2 | C | Must | **Must** |
| F7 | Responsive (360 px dan) | 5 | 4 | 3 | C (82% mobil internet, UzDaily; 80% mobil reja, AQSh 2015); mobil tajriba o'zimiz ko'rmadik | Must | **Must** |
| F8 | Aksiyalar ro'yxati, muddati o'tgani yashirin | 4 | 4 | 2 | A (3/5 da alohida URL, 1/5 yangilikda), C (X4) | Must | **Must** (oddiy) |
| F9 | Bosh sahifa rasmi, premium uslub | 3 | 3 | 1 | D (dalil yo'q, buyurtmachi ustuvorligi); Unsplash litsenziyasi A | Should | **Should** |
| F10 | Ko'p tilga tayyor tuzilma (faqat UZ) | 1 (hozir) | 3 | 2 | A (5/5 saytda ≥2 til, faqat TCM da UZ); OQ 12; OQ 22 | Must | **Must** (minimal, 5.2) |
| F11 | Demo belgisi | 3 | 4 | 1–2 | PRD o'zi (halollik); dalil D | Must | **Must** |

### 5.2 Har bir qaror uchun asos (dalil va qarshi dalil)
- **F1, F2:** Hamma 5 saytda bosh sahifa va katalog bor (T1, A). Qarshi dalil yo'q. Murakkabligi past. Must o'zgarmaydi.
- **F3a:** X1 (do'konni topish) eng kuchli xaridor muammosi (C). Qarshi: 5 saytdan 1 tasida qidiruv ko'rindi, lekin "ko'rinmadi" ≠ "yo'q" (T1). Uzbek yozuvida `o'`, `g'` ning bir nechta belgi variantlari bor (U+02BB, `'`, U+2018, 4.5): normallashtirmasak qidiruv "topilmadi" deydi. Bu kichik ish, shuning uchun F3a ichiga Must sifatida kiritishni taklif qilaman. **F3b (qavat filtri):** manba yo'q, hech qaysi raqobatchida ko'rinmadi, qavat kartochkada ko'rinadi. Could.
- **F4a:** Eng qimmat funksiya (murakkablik 5): demo qavat sxemasi yo'q (OQ 2), ko'p qavatli SVG yoki Leaflet prototipi qilinmagan (4.1), bepul xarita xizmatida 100 POI chegarasi va shartlari o'qilmagan (OQ 19). Lekin buyurtmachi CONFIRMED qilgan va X1 ni to'g'ridan-to'g'ri hal qiladi, shuning uchun Must qoladi. **Xavfni kamaytirish (FIKR):** (1) Must = qavat tanlash + bosiladigan do'kon zonasi + tanlanganini rang bilan ajratish + qisqa oyna; masshtab Should. (2) Qavat yorlig'i har kartochkada Must (F5a), ya'ni xarita kechiksa ham do'kon qavati ko'rinadi (T1 g'oya 3). (3) Faza 3 boshida 1 kunlik prototip.
- **F5:** Aloqa havolalari standartga tayanadi (A) va bepul. Telegram ulushi 3 ta manbada 70–88% (C), WhatsApp 2022 yilgi so'rovda yetakchi (qarama-qarshilik, 2.4); shu sabab `t.me` bilan birga telefon ham Must. Galereya (F5d) uchun dalil yo'q: Could.
- **F6:** Admin bo'lmasa ma'lumot kiritib bo'lmaydi, shuning uchun biznes bahosi 5. Stack tanlovi murakkablikka kuchli ta'sir qiladi (Django da tayyor admin, 4.3; boshqa stackda alohida yoziladi). Rasm yuklash eng xavfli qism (4.11, PRD xavf 7): hajm va tur cheklovi shart. Login urinishlarini cheklash MoSCoW dan qat'i nazar majburiy (AGENTS.md, 7-bo'lim).
- **F7:** Mobil ustuvorlik bo'yicha manbalar C daraja, O'zbekistonga aniq 82% (UzDaily). Bozordagi saytlarning mobil tajribasini o'zimiz tekshirmadik (OQ 15). Xaridorlar asosan telefonda, shuning uchun Must.
- **F8:** 3/5 saytda alohida aksiya sahifasi (A). Biznes foydasi uchun mustaqil dalil yo'q (vendor, C). Buyurtmachi so'zlari bo'yicha Must; eng oddiy shaklda: nomi, shartlari, muddati, do'kon. Tadbirlar (events) kiritilmaydi (5.3).
- **F9:** Dalil D. Murakkabligi 1, narxi $0 (Unsplash), lekin bosh sahifa rasmi odatda LCP ni belgilaydi (Lighthouse ≥ 80 mezoni). Shuning uchun rasm siqiladi va `loading="lazy"` qo'yilmaydi (ekran ichidagi rasm, web.dev). Should.
- **F10:** Xaridor uchun hozir qiymat 1 (faqat UZ), lekin 5 saytning hammasida ≥2 til bor (A) va OQ 12 tasdiqlangan. Taklif: **minimal** talab: barcha matn kodda emas, bitta joyda (kalit-matn) saqlanadi; til almashtirgich va RU/EN matn **yo'q**. OQ 22 (alifbo islohoti) ham matnni bir joyda saqlashni qo'llab-quvvatlaydi.
- **F11:** Demo ma'lumotlar o'ylab topilgan (OQ 1–3), belgilamasak ular haqiqiy deb o'qilishi mumkin. Murakkabligi past. Must.

### 5.3 PRD da yo'q nomzod g'oyalar (T1 1.5 va T4 dan)
| G'oya | Asos | Murakkab. | **Taklif** |
|---|---|---|---|
| Bo'sh / yuklanish / xato holati ("Hech narsa topilmadi") | TCM da "Loading..." va `/undefined` (A) | 1 | **Must** (sifat talabi, yangi funksiya emas) |
| Do'konning o'z URL i (ulashish uchun) | Dostyk da har do'konga alohida sahifa (A) | 1 | **Must** (kartochka baribir sahifa bo'ladi); "Ulashish" tugmasi **Could** |
| "Faqat aksiyali" filtri | Dubai Mall (A, 1/5) | 2 | **Could** |
| A–Z ro'yxat | Dubai Mall (A, 1/5) | 1 | **Could** |
| Bitta qidiruvda do'kon + aksiya | Dubai Mall tablari (A, 1/5) | 3 | **Could** |
| Tadbirlar (events) | 3/5 saytda alohida URL (A); PRD va TZ da talab yo'q | 3 | **Won't** hozir (OQ 24) |

### 5.4 Could va Won't (MVP dan tashqari)
- **Could (keyingi versiya):** Telegram bot va do'kon egasi kabineti (CONFIRMED yo'nalish, D1, D2); rus va ingliz matni; professional video (OQ 11); 2FA; QR belgilar (3.2); analitika va KPI o'lchash.
- **Won't (hozircha):** marketplace va onlayn to'lov (CONFIRMED tashqarida, OQ 7); mobil ilova va loyalty (`Unknown` narx); BLE, UWB, IoT, Wi-Fi analitika (uskuna, byudjetga sig'maydi); AI chatbot (PRD da yo'q); kirill yozuvida qidiruv (PRD ASSUMPTION).

### 5.5 Vaqt xavfi va kesish tartibi (FIKR)
Must ro'yxati katta (admin + rasm yuklash + xarita + 360 px), muddat 1–2 hafta (PRD xavf 3). Eng xavfli uchtasi: F4a (5), F6c (3), F7 xarita bilan (3). Vaqt yetmasa, kesish tartibi: **F9 → F4b masshtab → F5d galereya**. Must dan hech narsa o'z-o'zidan olib tashlanmaydi; ayniqsa muddati o'tgan aksiyani yashirish (PRD muvaffaqiyat mezoni) kesilmaydi.

### 5.6 PRD uchun takliflar (hali kiritilmagan; tasdiqdan keyin)
- **P1.** F3 ni F3a (Must, o'/g' normallashtirish bilan) va F3b (Could) ga ajratish.
- **P2.** F4 ni F4a (Must) va F4b masshtab (Should) ga ajratish; F5a da qavat yorlig'i xarita zaxirasi ekanini yozish; Faza 3 boshida xarita prototipi.
- **P3.** F5 da 1 ta asosiy rasm Must, galereya Could.
- **P4.** F10 ni "matn bitta joyda; til almashtirgich va RU/EN yo'q" deb aniqlashtirish.
- **P5.** Sifat talabi qo'shish: bo'sh, yuklanish va xato holatlari (hamma ro'yxat va xaritada).
- **P6.** F6 ga "login urinishlari cheklanadi, yuklanadigan rasm turi va hajmi tekshiriladi" deb yozish (hozir PRD xavf 7 da).
- **P7.** Tadbirlar (events) Won't deb ro'yxatga yozish va OQ 24 ni ochiq qoldirish.
- **P8.** F2, F7, F8, F9, F11, F1 o'zgarmaydi.

### 5.7 Dalil yetarli emas / qarama-qarshi
- **Qarama-qarshi:** (a) "Qidiruv 1/5 da ko'rindi" va X1 ning kuchi: raqobatchida kam ko'ringan funksiya zarur emas degani emas, nusxa JavaScript ni ko'rmagan (T1). (b) Telegram yoki WhatsApp ulushi (2.4).
- **Dalil yetarli emas:** O'zbekiston xaridorlari va do'kon egalari (OQ 17); biznes foydasining o'lchovi (analitika yo'q); mobil xarita tajribasi (OQ 15, 4.1); xarita xizmati shartlari (OQ 19); hosting shartlari (OQ 22, 23).
- **Yangi OQ:** OQ 24 (tadbirlar kerakmi, buyurtmachi); OQ 25 (F4 uchun minimal qabul mezoni va prototipga 1 kun ajratish, dasturchi).

## 6. AI modellar va API lar

**Xulosa: MVP da AI kerak emas** (PRD da AI funksiyasi yo'q; 5.4: AI chatbot Won't). Quyidagi ma'lumot faqat "keyin kerak bo'lsa" uchun. Narxlar 2026-12-20 da rasmiy sahifalardan o'qildi va tez o'zgaradi.

### 6.1 Narxlar (1 mln token uchun, USD)
| Model | Kirish | Chiqish | Batch (50%) | Izoh | Manba |
|---|---|---|---|---|---|
| Claude Haiku 5.5 (prompt ≤ 100 000 token) | $0,10 | $0,50 | $0,05 / $0,25 | Prompt 100 000 dan oshsa $0,50 / $2,50 | [Claude pricing](https://platform.claude.com/docs/en/about-claude/pricing.md) |
| Claude Sonnet 5.5 | $2 | $10 | $1 / $5 | | o'sha sahifa |
| Claude Opus 5.5 | $4 | $20 | $2 / $10 | | o'sha sahifa |
| Gemini 2.5 Flash-Lite | Bepul qatlamda $0; pullik $0,10 | Bepul $0; pullik $0,40 | | Bepul qatlamda so'rovlar Google mahsulotlarini yaxshilash uchun ishlatiladi | [Gemini pricing](https://ai.google.dev/gemini-api/docs/pricing) |
| Gemini 3.5 Flash | Bepul qatlamda $0; pullik $1,50 | Bepul $0; pullik $9 | | Xuddi shunday | o'sha sahifa |

### 6.2 Cheklovlar
- **Claude API bepul qatlami yo'q**, yangi akkauntga bepul kredit berilmaydi; minimal xarid **$5** (rasmiy FAQ). Bu butun loyiha byudjetiga teng, shuning uchun sizning ruxsatingizsiz ishlatilmaydi. Veb-qidiruv vositasi alohida: $10 / 1000 qidiruv. Tarif darajalari (Start, Build, Scale) bor, aniq limit raqamlari o'qilmadi (`Unknown`).
- **Gemini:** bepul qatlam bor, lekin limitlar loyiha bo'yicha va model bo'yicha farq qiladi, oshsa 429 xatosi qaytadi ([rate limits](https://ai.google.dev/gemini-api/docs/rate-limits)). Bepul qatlamda ma'lumot mahsulotni yaxshilashga ishlatiladi: do'konlarning maxfiy ma'lumotini bunday qatlamga yubormaslik kerak (FIKR). Bepul qatlam O'zbekistonda mavjudmi, sahifada aytilmagan, faqat "Available regions" havolasi bor (OQ 26).
- **O'zbek tilida token soni** o'lchanmadi (`Unknown`). Claude 4.7 va undan yangi modellar yangi tokenizatordan foydalanadi, bir xil matn uchun taxminan 30% ko'p token chiqaradi (rasmiy sahifa); o'zbek lotin matni uchun farq noma'lum.

### 6.3 Taxminiy hisob (ASSUMPTION: har so'rovda 1 500 kirish va 300 chiqish token)
1000 so'rov uchun: Haiku 5.5 ≈ $0,30; Sonnet 5.5 ≈ $6; Opus 5.5 ≈ $12 (hisob: kirish × narx + chiqish × narx). Token sonlari mening taxminim, o'lchov emas.

### 6.4 Qayerda kerak bo'lishi mumkin (FIKR, hammasi MVP dan keyin)
Ish vaqti va yo'nalish bo'yicha savol-javob boti (vendorlar shunday yechim sotadi, 3.2); do'kon tavsifini RU va EN ga tarjima qilish (F10 kengayganda). Bular uchun narxi eng past model yetarlimi, sinab ko'rilmagan.

## 7. Qarama-qarshiliklar (jamlanma)
| Mavzu | Manba A | Manba B | Qaysi biriga ishondik |
|---|---|---|---|
| Render bepul Postgres | Blog: 256 MB, 90 kun | Rasmiy: 30 kun | Rasmiy (A) |
| Railway bepul reja krediti | Bir hujjat: oyiga $1 | Boshqasi: oyiga $5 | Hal qilinmadi (4.7) |
| Neon bepul reja | Eski sahifalar: 0,5 GB, 191,9 hisoblash soati | 2026-11 sahifalari: loyiha boshiga 1 GB, 100 CU-soat | Yangi (sanasi bor), lekin eski narx sahifasi ham saytda turibdi |
| Claude Sonnet 5 narxi | Eski sahifa: $2/$10 faqat 2026-08-31 gacha, keyin $3/$15 | Joriy sahifa: $2/$10 doimiy, o'sish bekor qilingan | Joriy (rasmiy qaydi) |
| `loading="lazy"` qo'llab-quvvatlash | web.dev: Safari 15.4, Firefox 75 | caniuse: Safari 16.4 dan, Firefox 121 dan to'liq | Fallback bor, amaliy farq kichik (4.9) |
| Telegram yoki WhatsApp | Telegram 70–88% (3 manba) | WhatsApp 2022 so'rovda yetakchi | Ikkala aloqa havolasi Must (2.4, 5.2) |
| Internet kirish ulushi | 87% | 89%; 99,3% (10 yosh va undan katta) | Ta'riflar farq qiladi |
| ExpoFP bepul paketi | Rasmiy: bor, 100 POI | Uchinchi tomon: ko'rsatilmagan | Rasmiy (A), shartlari o'qilmagan (OQ 19) |
| Dubai Mall qidiruvi va TCM xaritasi | Havola/panel bor | Nusxada natija/tarkib bo'sh | Real brauzer kerak (OQ 15) |

## 8. Tavsiya (fikr; qaror Faza 3 da dasturchi tomonidan)
**Bu bo'lim FIKR. Fakt va fikr aralashmasin: faktlar 1–7 bo'limlarda, havolalari bilan.** Hech narsa tanlanmagan.

### 8.1 O'xshash loyihalar nimani qanday hal qilgan (T1, T3)
- **Yaxshi:** bitta qidiruvda do'kon, aksiya, tadbir va filtrlar (Dubai Mall); qavat yorlig'i do'kon yonida (Dostyk, Mall of İstanbul); aksiya va tadbirlar alohida URL da (3/5); 3 tilli sayt (Toshkent City Mall).
- **Yomon:** yuklanmagan ro'yxatlar va `/undefined` havolalar (Toshkent City Mall); ko'p saytda qidiruv yoki xarita nusxada ko'rinmadi (real brauzer tekshirmadik, OQ 15); do'kon kartochkasi kambag'al (nom va qavat).
- **Sotuvchi yechimlari** (Mallcomm, Mall Maverick, ExpoFP, Mappedin) mavjud, lekin ko'pining narxi `Unknown` yoki oyiga $149 dan (ExpoFP DIY); bizning byudjetga sig'maydi.

### 8.2 Interaktiv qavat xaritasi qanday quriladi (qiyin qism)
**Faktlar:** Leaflet rasmni xarita sifatida ko'rsatishi mumkin: `L.CRS.Simple` koordinata tizimi, `ImageOverlay` bilan rasm, `minZoom` manfiy qilinadi, koordinatalar `[y, x]` tartibida ([Leaflet CRS.Simple](https://leafletjs.com/examples/crs-simple/crs-simple.html), [Overlays](https://leafletjs.com/examples/overlays/)). Poligon va marker qo'shiladi, bosilganda oyna chiqadi. Ko'p qavat: har qavat alohida qatlam (ochiq misol: [indoor-maps](https://anthonyblackham.github.io/indoor-maps/), sifati tekshirilmadi).
**Fikr (qadamlar):** (1) demo qavat sxemasini 2 qavat uchun bepul vektor vositada chizish; (2) har do'kon zonasini poligon sifatida saqlash (ma'lumotlar bazasida, do'kon bilan bog'liq); (3) qavat tanlagich bir vaqtda bitta qavat qatlamini ko'rsatadi; (4) do'kon bosilsa ajratiladi va kartochka ochiladi; (5) qidiruv natijasidan "Xaritada ko'rish" shu do'konni ajratadi.
**Alternativlar:** oddiy SVG va qo'lda yozilgan pan/zoom (kutubxonasiz, lekin telefonda qiyin); ExpoFP bepul paket (100 POI, reklama, shartlar o'qilmagan, OQ 19). **Eng katta xavf:** telefonda siljitish/masshtab amalda tekshirilmagan: Faza 3 boshida 1 kunlik prototip (OQ 25).

### 8.3 Do'kon ma'lumotini kim va qanday yangilaydi
| Model | Qanday ishlaydi | Dalil | Bizga |
|---|---|---|---|
| Faqat mall administratori (qo'lda) | Admin panelda hamma kiritiladi | PRD (CONFIRMED vaqtincha) | **MVP** |
| Tenant o'zi, mall tasdiqlaydi | Do'kon kabineti, tasdiqlash | Vendorlar tasvirlagan (C) | 2-bosqich (CONFIRMED yo'nalish) |
| Telegram bot | Do'kon egasi bot orqali yuboradi | Telegram keng tarqalgan (2.2, C) | 2-bosqich; narxi va qiyinligi tadqiq qilinmadi (`Unknown`) |
| Qo'lda "quvish" | Telefon va xabarlar | Mall Maverick, Mallcomm keysi (C) | Muammo shu: eskirish xavfi (PRD xavf 2, 8) |
**Fikr:** MVP da eskirishni kamaytirish uchun muddati o'tgan aksiya avtomatik yashirinadi (PRD mezoni) va adminda har do'kon uchun "oxirgi o'zgarish sanasi" ko'rinadi (yangi taklif, hali PRD da yo'q). Mas'ul shaxs: OQ 4.

### 8.4 Vositalar va stek (taqqoslash natijasi, tanlov emas)
| Variant | Afzallik | Kamchilik | Eslatma |
|---|---|---|---|
| **A. Django + Postgres + Leaflet (oddiy JS)** | Tayyor admin, autentifikatsiya, CSRF/XSS himoyasi (4.3, 4.8); Python tajribasi bor dasturchi uchun tabiiy (FIKR); kam qism | Python server kerak (statik hosting emas) | Hosting: Render (uxlaydi, fayllar saqlanmaydi) yoki Railway (narxi noaniq) |
| **B. Next.js + Postgres + Leaflet** | Rasm komponenti avtomatik; Vercel bilan yaxshi (vendor tavsifi, C) | Admin alohida yoziladi; Vercel Hobby faqat notijorat (OQ 22); JS bilimi noma'lum | Netlify Free bor (OQ 23) |
| **C. Statik sayt + JSON (Cloudflare Pages)** | Eng arzon, cheksiz statik trafik | F6 admin (login, yuklash) **bajarilmaydi**: faqat zaxira | |

**Ma'lumotlar bazasi (bepul):** Neon Free: 100 loyiha, loyiha boshiga 1 GB, 100 CU-soat/oy, 5 daqiqa faolsizlikdan keyin uxlaydi, karta kerak emas ([Neon FAQ, 2026-11-09](https://neon.com/faqs/managed-postgres-databases-free-tier), [limitlar, 2026-11-03](https://neon.com/faqs/free-plan-limits-and-quotas)); limitga yetsa compute keyingi oygacha to'xtashi mumkin ([Neon](https://neon.com/2024-plan-updates), eski sahifa). Supabase Free: 500 MB, 1 hafta faolsizlikdan keyin pauza (4.2). SQLite: sayt kuniga 100 000 so'rovdan kam bo'lsa yetarli ([sqlite.org](https://www.sqlite.org/whentouse.html)), lekin **fayl tizimi saqlanmaydigan hostingda (Render Free) SQLite ma'lumoti yo'qoladi**, shuning uchun u yerda mos emas.
**Hosting (bepul):** 4.2 va 4.7 jadvallari: Cloudflare Pages (faqat statik), Render (15 daqiqadan keyin uxlaydi, fayl tizimi saqlanmaydi), Vercel Hobby (notijorat), Netlify Free (300 kredit/oy), Railway Free ($1 yoki $5/oy, uxlaydi), Hobby $5/oy (byudjetni to'liq egallaydi). Laravel, FastAPI, Fly.io tadqiq qilinmadi.
**Yangi muammo (rasm yuklash):** uxlaydigan va fayl saqlamaydigan bepul hostingda admin yuklagan rasmlar yo'qolishi mumkin. Variantlar: demo rasmlarni repoga statik fayl qilib qo'yish; tashqi saqlash (narxi va shartlari o'qilmagan, `Unknown`). Bu F6c va F5c ga ta'sir qiladi (OQ 27).

### 8.5 Umumiy tavsiya (FIKR)
1. MVP funksiyalari 5.1 dagi MoSCoW bo'yicha; AI yo'q; pullik narsa yo'q.
2. Stek tanlovi Faza 3 da: A va B ni dasturchi ko'nikmasi va hosting shartlari bo'yicha qaytadan solishtirish; C faqat zaxira.
3. Xarita: Leaflet `CRS.Simple` yo'nalishi bilan 1 kunlik prototip, so'ngra qaror.
4. Faza 3 dan oldin hal qilinishi kerak: OQ 19, 22, 23, 25, 27.
5. Tadqiqotda hali yo'q: real telefonda raqobatchilar (OQ 15), real intervyular (OQ 17), Laravel/FastAPI/Fly.io.

## Manbalar
Manbalar har bo'limda havola va sana bilan keltirilgan (tekshirildi 2026-12-20). 6-bo'limdagi narxlar va 8.4 dagi Neon limitlari ham shu sanada o'qilgan.
