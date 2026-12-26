# Bilim bo'shliqlari jurnali (Learning log)

> AI siz so'ramagan texnik qaror qilganda yoki siz bilmagan narsa chiqqanda shu yerga yozadi.
> Bu fayl portfoliongizning eng qimmatli qismi: u nimani **o'rganganingizni** ko'rsatadi.
> `savol` buyrug'i bilan `needs review` mavzulari bo'yicha o'zingizni tekshiring.

<!-- Format:
## YYYY-MM-DD — <Mavzu> (masalan: SQLite va PostgreSQL)
- **Faza / stage:**
- **Qaror / vaziyat:** nima bo'ldi
- **Nega:** oddiy tilda tushuntirish
- **Muqobil:** nima tanlanmadi va qachon u yaxshiroq bo'lardi
- **Tekshiruv savoli:** ...
- **Holat:** needs review | understood
-->

## 2026-12-17 — Avtomatik transkripsiyani talqin qilish
- **Faza / stage:** 1
- **Qaror / vaziyat:** Ovozli xabarlarda "to'lov moslashgan" deyilgan, lekin kontekstdan (telefon, planshet, kompyuter) bu "to'liq moslashgan" (responsive) ekani ko'rinadi. Shuning uchun uni to'lov talabi deb olmadim, talqinni brainstorm yozuviga va PRD da ASSUMPTION sifatida yozamiz.
- **Nega:** Speech-to-text tovushga qarab so'z tanlaydi, ma'noga qarab emas. Talabni gap kontekstidan tekshirmasdan olsangiz, keraksiz narsa (to'lov tizimi) quriladi.
- **Muqobil:** Buyurtmachidan so'rash eng ishonchli yo'l; bu topshiriqda iloji yo'q, shuning uchun taxmin + `OPEN_QUESTIONS.md`.
- **Tekshiruv savoli:** Nega noaniq so'zni jim o'zingiz hal qilib qo'ymasdan, ASSUMPTION deb yozib qo'yish kerak?
- **Holat:** needs review

## 2026-12-17 — MVP chegarasi va ustuvorliklar o'rtasidagi ziddiyat
- **Faza / stage:** 1
- **Qaror / vaziyat:** Siz ustuvorlik №2 qilib "do'konlar o'zi yangilashi"ni tanladingiz, lekin uning ikkala yo'li (bot, ijarachi kabineti) MVP dan chiqarilgan. Men buni jim hal qilmadim: PRD da ASSUMPTION qildim (MVP da markaz xodimi kiritadi) va OQ 10 ga yozdim. Shuningdek, aksiyalar va foto/video sizning MVP ro'yxatingizda yo'q edi: PRD da Should/Could qildim (OQ 11).
  "To'lov moslashgan" bo'yicha 1-yozuvda "ASSUMPTION" degandim, siz esa qaror qilmaslikni so'radingiz. To'g'ri holat: OQ 7 (ochiq), qaror yo'q.
- **Nega:** Ustuvorlik ro'yxati va MVP ro'yxati ikki alohida hujjat. Ular bir-biriga mos kelmasa, ish tugagach "ikkinchi muhim narsa qani?" degan savol chiqadi. Qisqa muddatda doirani kesganda eng avval shu mosligini tekshirish kerak.
- **Muqobil:** MVP ga eng yengil self-service yo'lini kiritish (masalan, do'kon egasiga o'z kartochkasini tahrirlash huquqi). Bu rollar va moderatsiyani talab qiladi, 1–2 haftaga sig'maydi.
- **Tekshiruv savoli:** Ustuvorlik №2 MVP da bajarilmasa, birinchi versiyada ma'lumotni kim va qanday kiritadi? Nega bu hozircha qabul qilsa bo'ladigan kelishuv?
- **Holat:** needs review

## 2026-12-20 — Research rejasini PRD dan keltirib chiqarish
- **Faza / stage:** 2 (tayyorgarlik)
- **Qaror / vaziyat:** Research rejasida har bir savolni PRD talabiga (F4, F6...) yoki ochiq savolga (OQ 14...) bog'ladim. Siz ko'rsatgan 3 ta raqobatchiga ikkita nomzod qo'shdim, chunki qo'llanma kamida 5 ta o'xshash loyiha talab qiladi (qo'shilganlar taklif, siz tasdiqlaysiz). Faqat bepul manba va vositalar: $5 limit sababli. Dubay City Mall va MallSini nomlarini taxmin qilmadim, ularni savol qildim.
- **Nega:** Savoli talabga bog'lanmagan tadqiqot "qiziq, lekin kerak emas" ma'lumot to'playdi va byudjet (vaqt, tokenlar) behuda ketadi. Savol qaysi qarorga xizmat qilishini bilsangiz, qachon to'xtashni ham bilasiz.
- **Muqobil:** Qo'llanmadagi tayyor promptni berib, AI ga o'zi hamma narsani qidirtirish. Tezroq, lekin nima va nega tekshirilgani noma'lum qoladi, byudjetni boshqarib bo'lmaydi.
- **Tekshiruv savoli:** Nega R1 (raqobatchilar) dagi har bir mezon PRD ning F-raqamiga bog'langan? Bu keyin Faza 3 da nimaga yordam beradi?
- **Holat:** needs review

## 2026-12-20 — Rasmni xarita sifatida ko'rsatish (Leaflet CRS.Simple) va bepul hostingda fayl yo'qolishi
- **Faza / stage:** 2
- **Qaror / vaziyat:** Qavat xaritasi uchun Leaflet ning `CRS.Simple` rejimini nomzod qildim: u ko'cha xaritasi o'rniga oddiy rasm yoki sxemani koordinatalar tizimi bilan ko'rsatadi, do'kon zonalari esa poligon bo'ladi. Shuningdek, Render Free kabi hostingda fayl tizimi doimiy emasligi sababli SQLite ma'lumoti va admin yuklagan rasmlar yo'qolishi mumkinligini topdim (OQ 27). Hali prototip qilinmagan, shuning uchun bu fikr, tasdiqlangan qaror emas.
- **Nega:** Ichki qavat uchun yer xaritasi kerak emas, faqat "rasm + nuqtalar" kerak. Fayl tizimi qayta ishga tushganda tozalanadigan hostingda doimiy ma'lumotni faylda saqlab bo'lmaydi.
- **Muqobil:** Qo'lda yozilgan SVG pan/zoom (kutubxonasiz, telefonda qiyin); ExpoFP bepul paketi (100 ta joy, reklama, shartlari o'qilmagan).
- **Tekshiruv savoli:** Nega Render Free da SQLite fayliga yozilgan do'kon ma'lumoti bir kun keyin yo'qolishi mumkin, va buni qanday oldini olamiz?
- **Holat:** needs review


## 2026-12-23 — Monolit va tayyor admin: nega "kamroq qism" tezroq
- **Faza / stage:** 3
- **Qaror / vaziyat:** Stek tanlashda (Django monolit, Django API + React, Next.js) men Django monolitni tavsiya qildim va siz uni tanladingiz. Django da admin panel, login va CSRF himoyasi tayyor; boshqa variantlarda ularni o'zingiz yozasiz.
- **Nega:** 4 kunlik muddatda eng katta xavf vaqt. Har qo'shimcha qism (alohida frontend, alohida API, ikkinchi deploy) yangi xato va yangi o'rganish yuki. Tayyor, ko'p sinalgan qism xavfsizlik uchun ham ishonchliroq: parol saqlash va CSRF ni noldan yozish xato qilish xavfi bor.
- **Muqobil:** Next.js to'liq stek (zamonaviy, lekin admin va login qo'lda); Django API + React (TZ ga yaqin, lekin ikki loyiha).
- **Tekshiruv savoli:** Nega admin panelni noldan yozish o'rniga Django ning tayyoriga tayandik, va bu qaysi xavfni kamaytiradi?
- **Holat:** needs review

## 2026-12-23 — Many-to-many: bog'lovchi jadval nima uchun kerak
- **Faza / stage:** 3
- **Qaror / vaziyat:** Do'kon bir nechta kategoriyada bo'la oladi va kategoriyada ko'p do'kon bor. Siz shu qoidani aytdingiz; men uni N:M (many-to-many) deb nomladim va `STORE_CATEGORY` bog'lovchi jadvali bilan ko'rsatdim. Do'kon→zonalar esa 1:N.
- **Nega:** Bir ustunda ikki kategoriyani saqlab bo'lmaydi (qidirish va filtrlash buziladi). Bog'lovchi jadvalning har qatori bitta juftlik: (do'kon, kategoriya). Juftlik takrorlanmasligi uchun ikkalasi birgalikda noyob bo'ladi. Django buni `ManyToManyField` bilan o'zi yaratadi.
- **Muqobil:** Bitta kategoriya (oddiy, lekin ikki toifali do'kon filtrda yo'qoladi); erkin matn teglar (imlo xatosi filtrni buzadi).
- **Tekshiruv savoli:** "Poyabzal" va "Erkaklar kiyimi" kategoriyalarida bo'lgan do'kon bazada nechta qator hosil qiladi va qayerda?
- **Holat:** needs review

## 2026-12-23 — Vaqtinchalik fayl tizimi va rasmni bazada saqlash
- **Faza / stage:** 3
- **Qaror / vaziyat:** Bepul hostingda (Render Free) fayl tizimi doimiy emas, shuning uchun admin yuklagan rasm server qayta yonganda yo'qoladi. Siz rasmni bazada saqlashni tanladingiz.
- **Nega:** Baza serverdan alohida (Neon), shuning uchun u yerdagi ma'lumot server qayta yonsa ham qoladi. Evaziga: rasm bazaning 1 GB limitidan joy oladi, va rasmni berish uchun qo'shimcha kod kerak. Do'kon soni kam (taxminan 30, OQ 1) va har do'konga 1 rasm bo'lgani uchun bu hozir qabul qilsa bo'ladigan kelishuv.
- **Muqobil:** Tashqi rasm saqlash xizmati (limit va karta talabi tekshirilmagan, $5 qoidasiga to'qnashishi mumkin); rasmni repoda statik fayl qilish (admin yuklashi ishlamaydi).
- **Tekshiruv savoli:** Nega rasmni serverdagi papkaga yozish bu hostingda ishonchsiz, va bazada saqlashning narxi nima?
- **Holat:** needs review

## 2026-12-23 — Faqat o'qiydigan JSON va so'rovlar sonini cheklash
- **Faza / stage:** 3
- **Qaror / vaziyat:** Qidiruv va xarita uchun kichik, faqat o'qiydigan JSON yo'llari bo'ladi; yozish (qo'shish, o'zgartirish) faqat Django admin da qoladi. Siz buni to'liq REST API o'rniga tanladingiz.
- **Nega:** Himoya qilinadigan yozish yo'li qancha kam bo'lsa, xavf shuncha kam. Lekin ommaviy yo'l ham so'rovlar sonini cheklashni talab qiladi (AGENTS.md): aks holda kimdir uni cheksiz so'rab serverni band qiladi.
- **Muqobil:** API umuman yo'q (qidiruv har safar sahifani yangilaydi); to'liq REST API (4 kunga ortiqcha).
- **Tekshiruv savoli:** JSON yo'li faqat o'qiydigan bo'lsa ham, nega unga so'rovlar sonini cheklash kerak?
- **Holat:** needs review

## 2026-12-23 — "Uxlaydigan" bepul hosting va birinchi so'rov kechikishi
- **Faza / stage:** 3
- **Qaror / vaziyat:** Render Free 15 daqiqa trafiksiz qolsa uxlaydi (uyg'onishi taxminan 1 daqiqa), Neon baza 5 daqiqadan keyin uxlaydi. Siz tezlikdan xavotir bildirdingiz; biz uni yo'q qila olmaymiz, ochiq aytamiz va deploydan keyin o'lchaymiz.
- **Nega:** Bepul tarif uchun to'lamaysiz, serverni doim ishlatib turish uchun pul to'lanadi. Birinchi kirgan odam uyg'otuvchi bo'ladi. Baholovchi uxlab yotgan saytni ochishi mumkin, shuning uchun README da buni aytish halol va foydali.
- **Muqobil:** Doim ishlaydigan pullik hosting ($5 byudjetni yeydi); saytni uyg'oq tutuvchi so'rovlar (shartlar ruxsat berishi tekshirilmagan).
- **Tekshiruv savoli:** Nega "bepul va sekin birinchi ochilish" bu loyihada qabul qilingan kelishuv, va uni qanday ochiq ko'rsatamiz?
- **Holat:** needs review

## 2026-12-23 — Vaqt cheklovida bosqichlarga bo'lish
- **Faza / stage:** 3
- **Qaror / vaziyat:** Bor vaqt 21–23 soat (3 ish sessiyasi). Siz 4 bosqichli rejani tanladingiz: har bosqich oxirida tegli, ishlaydigan versiya.
- **Nega:** Vaqt tugasa ham oxirgi tegli versiya ishlaydi. Eng xavfli qism (xarita) sayqaldan oldin keladi, shunda unga tuzatish uchun vaqt qoladi. Kesish tartibi oldindan aytilgan (F9 → F4b → F5b), Must ni esa faqat siz kesasiz.
- **Muqobil:** 3 katta bosqich (xarita oxirida, xavfli); xaritani birinchi qilish (katalogsiz ko'rsatadigan narsa kam).
- **Tekshiruv savoli:** Nega xaritani sayqaldan oldin, aksiyalardan keyin emas, qo'yamiz?
- **Holat:** needs review

## 2026-12-23 — Sozlamalar muhit o'zgaruvchilarida, maxfiy kalit kodda emas
- **Faza / stage:** 4 (0.1.0)
- **Qaror / vaziyat:** `settings.py` kalitni, debug rejimini va bazani `.env` / muhit o'zgaruvchilaridan oladi. Kalit bo'lmasa ilova hech qaerda (mahalliy ishda ham) ishga tushmaydi: standart qiymat yo'q. `DATABASE_URL` bo'sh bo'lsa mahalliy SQLite ishlatiladi.
- **Nega:** Kod GitHub ga ketadi, kalit esa hech qachon. Git tarixi hamma narsani eslab qoladi, shuning uchun kalit bir marta tushsa ham uni almashtirish kerak bo'ladi. SQLite bilan Neon akkauntisiz ishlash mumkin.
- **Muqobil:** Kalitni `settings.py` ga yozish (xavfli); faqat PostgreSQL (akkaunt kerak).
- **Tekshiruv savoli:** Nega `DJANGO_SECRET_KEY` uchun standart qiymat qo'ymadik?
- **Holat:** needs review

## 2026-12-23 — O'chirishda nima bo'ladi: PROTECT va CASCADE
- **Faza / stage:** 4 (0.1.0)
- **Qaror / vaziyat:** Qavat o'chirilsa va unda zonalar bo'lsa, Django o'chirishga yo'l qo'ymaydi (PROTECT). Do'kon o'chirilsa, uning zonalari va aksiyalari birga o'chadi (CASCADE).
- **Nega:** Qavatni adashib o'chirsangiz, bir nechta zona jimgina yo'qolmasin. Do'konsiz zona yoki aksiya esa ma'nosiz, shuning uchun ular do'kon bilan ketadi.
- **Muqobil:** Hamma joyda CASCADE (oson, lekin ma'lumot yo'qolishi xavfi); SET_NULL (zonani do'konsiz qoldirardi, bu qoidaga zid, OQ 29).
- **Tekshiruv savoli:** Nega qavat uchun PROTECT, do'kon uchun CASCADE?
- **Holat:** understood (2026-12-25: dasturchi o'z so'zlari bilan to'g'ri tushuntirdi: PROTECT xaritani buzishdan, CASCADE egasiz zonalardan saqlaydi)

## 2026-12-23 — Rollar Django guruhlari va ruxsatlar orqali
- **Faza / stage:** 4 (0.1.0)
- **Qaror / vaziyat:** Ikki guruh ("Bosh admin", "Kontent admin") `setup_roles` buyrug'i bilan yaratiladi. Bosh admin foydalanuvchilarni boshqaradi, lekin boshqani superuser qila olmaydi va superuserlarni ko'rmaydi.
- **Nega:** Foydalanuvchini tahrirlay oladigan odam o'zini ham eng yuqori huquqli qilib qo'yishi mumkin edi. Buyruq takrorlanuvchan, shuning uchun baza almashsa ham (Neon) rollar bir xil tiklanadi. Testlar buni himoya qiladi.
- **Muqobil:** Hammaga superuser berish (xavfli); rollarni migratsiyada yaratish (ruxsatlar u paytda hali yo'q).
- **Tekshiruv savoli:** Nega bosh adminga ham "is_superuser" maydonini yashirdik?
- **Holat:** needs review

## 2026-12-23 — Testlar xatoni topdi: bo'sh DATABASE_URL
- **Faza / stage:** 4 (0.1.0)
- **Qaror / vaziyat:** `.env.example` dagidek bo'sh `DATABASE_URL=` kutubxonada "baza ko'rsatilgan" deb o'qilib, sozlamani buzdi. Testlar ishga tushmaganda buni sezmasdik; endi bo'sh qiymat "berilmagan" hisoblanadi.
- **Nega:** Bo'sh qator va umuman yo'q qiymat bir xil emas. Test yozish deploydan oldin xatoni topishga yordam beradi.
- **Muqobil:** `.env.example` dan shu qatorni olib tashlash (xatoni yashirardi).
- **Tekshiruv savoli:** Nega bo'sh `DATABASE_URL` va yo'q `DATABASE_URL` ni bir xil qabul qildik?
- **Holat:** needs review

## 2026-12-23 — Brute-force himoyasi: login urinishlarini cheklash (django-axes)
- **Faza / stage:** 4 (0.1.0)
- **Qaror / vaziyat:** 5 ta noto'g'ri urinishdan keyin shu IP 15 daqiqaga bloklanadi, hatto to'g'ri parol bilan ham (HTTP 429). Kutubxona: django-axes 9.1.1.
- **Nega:** Admin paneli internetda ochiq, parolni cheksiz taxmin qilishga yo'l qo'ysak, bot uni topib oladi. Tayyor, tekshirilgan kutubxona o'zimiz yozgan hisoblagichdan xavfsizroq.
- **Muqobil:** O'zimiz yozgan hisoblagich; django-ratelimit-backend (eskirgan ko'rindi). Render orqasidagi IP masalasi hali hal bo'lmagan (OQ 39).
- **Tekshiruv savoli:** Nega bloklash to'g'ri parolni ham rad etadi?
- **Holat:** needs review

## 2026-12-23 — /health: bazaga tegmaydigan tekshiruv
- **Faza / stage:** 4 (0.1.0)
- **Qaror / vaziyat:** `GET /health` faqat "ok" va versiyani qaytaradi, bazaga murojaat qilmaydi.
- **Nega:** Neon bazasi uxlab qolishi mumkin; sog'liq tekshiruvi shu sababli sekin yoki xato bo'lib qolmasin. Deploydan keyin shu manzil bilan versiya to'g'ri chiqqanini tekshiramiz.
- **Muqobil:** Baza so'rovi bilan tekshirish (haqiqiy ulanishni ko'rsatadi, lekin uxlab yotgan bazani "buzilgan" deb ko'rsatishi mumkin).
- **Tekshiruv savoli:** Nega `/health` bazaga murojaat qilmaydi?
- **Holat:** needs review

## 2026-12-25 — Ishlab chiqarish serveri: gunicorn va WhiteNoise
- **Faza / stage:** 4 (0.1.0)
- **Qaror / vaziyat:** Saytni `runserver` emas, `gunicorn` ishga tushiradi; statik fayllarni (admin CSS) WhiteNoise shu jarayonning o'zidan beradi.
- **Nega:** `runserver` faqat ishlab chiqish uchun, bir vaqtda ko'p so'rovni ko'tarmaydi va xavfsizlik uchun mo'ljallanmagan. Bepul hostingda alohida statik server qo'yish ortiqcha murakkablik. Mahalliy sinov: gunicorn `/health` va admin CSS ni berdi, noto'g'ri `Host` ni 400 bilan rad etdi.
- **Muqobil:** Alohida statik hosting (CDN); `runserver` (xavfli).
- **Tekshiruv savoli:** Nega `runserver` ni ishlab chiqarishda ishlatmaymiz?
- **Holat:** needs review

## 2026-12-25 — build.sh: xato bo'lsa deploy to'xtaydi
- **Faza / stage:** 4 (0.1.0)
- **Qaror / vaziyat:** `build.sh` boshida `set -o errexit` bor: birorta buyruq xato bersa, skript to'xtaydi va yangi versiya ishga tushmaydi.
- **Nega:** Migratsiya yarim yo'lda xato bersa, sayt buzuq holda yuqoriga chiqmasligi kerak; eski ishlaydigan versiya turaveradi.
- **Muqobil:** Xatoni e'tiborsiz qoldirish (sayt jimgina buzilishi mumkin).
- **Tekshiruv savoli:** `build.sh` ni ikkinchi marta ishga tushirsak nima bo'ladi va nega bu muhim?
- **Holat:** needs review

## 2026-12-25 — Oddiy CSS va "mobil birinchi" uslub
- **Faza / stage:** 4 (0.2.0 boshi)
- **Qaror / vaziyat:** Dizayn qo'lda yozilgan oddiy CSS bilan; avval 360 px (telefon) uchun yoziladi, keyin `min-width: 768px` bilan kompyuterga kengaytiriladi. To'rt rang CSS o'zgaruvchilarida (`--blue`, `--orange`, `--bg`, `--text`), ya'ni rangni bitta joyda o'zgartirsa bo'ladi.
- **Nega:** Asosiy foydalanuvchi telefonda (PRD F7). Kichik ekranni birinchi yozish kamroq kod va kamroq xato beradi. Qo'shimcha vosita (Node, Tailwind) deploy'ni murakkablashtirmaydi.
- **Muqobil:** Bootstrap (tez, lekin hamma saytga o'xshaydi), Tailwind (build bosqichi kerak).
- **Tekshiruv savoli:** `@media (min-width: 768px)` blokida nima yoziladi va nega ekranni kichikdan boshlab yozdik?
- **Holat:** needs review

## 2026-12-25 — Rang kontrasti: to'q sariq tugmada nega oq emas, to'q matn
- **Faza / stage:** 4 (0.2.0 boshi)
- **Qaror / vaziyat:** `#F97316` (to'q sariq) tugmalarda matn rangi `#1F2937` (to'q), oq emas.
- **Nega:** Matn va fon rangi o'rtasidagi kontrast WCAG AA bo'yicha oddiy matn uchun kamida 4.5:1 bo'lishi kerak. Oq matn to'q sariqda 2.80:1 beradi (o'qish qiyin), to'q matn 5.24:1. Raqamlarni skript bilan hisobladim, ko'z bilan emas.
- **Muqobil:** Oq matn qoldirish (rasmdagi kabi chiroyli, lekin ko'zi yomon ko'radiganlarga o'qilmaydi).
- **Tekshiruv savoli:** Kontrast nisbati nimani o'lchaydi va nega rangni "ko'zga yaxshi ko'rinyapti" deb tekshirish yetarli emas?
- **Holat:** needs review

## 2026-12-25 — Jimgina o'tkazib yuborilgan xato (`|| echo`) kirishni to'sib qo'ydi
- **Faza / stage:** 4 (0.1.0)
- **Qaror / vaziyat:** `build.sh` da `createsuperuser ... || echo "skipped"` bor edi. Email o'zgaruvchisi berilmagani uchun admin yaratilmadi, lekin build "muvaffaqiyatli" tugadi. Keyin 5 ta kirish urinishi django-axes tomonidan bloklandi.
- **Nega:** Xatoni yashiradigan `|| echo` build'ni yiqitmaydi, ammo muammo keyinroq, tushunarsiz joyda chiqadi. Mahalliy takrorlab tasdiqladim: emailsiz foydalanuvchi soni 0, uchala o'zgaruvchi bilan 1 va kirish 302 beradi.
- **Muqobil:** Skriptni xatoda to'xtatish (lekin foydalanuvchi allaqachon bo'lsa ham xato beradi) yoki email uchun standart qiymat qo'yish.
- **Tekshiruv savoli:** Nega "xatoni yashirish" qisqa muddatda qulay, lekin keyin qimmatga tushadi? Buni qanday oldini olamiz?
- **Holat:** needs review

## 2026-12-26 — Matnni normallashtirish tartibi (Unicode, NFKC)
- **Faza / stage:** 4 (Stage 2)
- **Qaror / vaziyat:** Qidiruvda o' va g' ni har xil apostrof bilan yozish mumkin. Barchasini bitta `'` ga keltirdik. Test `´` belgisi bilan xato topdi: NFKC uni "bo'sh joy + belgi" ga aylantirib yuborgan, shuning uchun almashtirish NFKC dan OLDIN bajariladi.
- **Nega:** Normallashtirish bir nechta qadam bo'lsa, tartib natijani o'zgartiradi. Test yozmaganimizda bu xato faqat bir foydalanuvchida chiqardi.
- **Muqobil:** Bazada qidirish (ILIKE). SQLite va PostgreSQL belgilarni har xil solishtiradi, shuning uchun Python da qildik; do'konlar minglabga chiqsa qayta ko'ramiz.
- **Tekshiruv savoli:** Nega rasm yuklashda faylning nomiga yoki brauzer aytgan turiga emas, birinchi baytlariga qaraymiz?
- **Holat:** understood (13:53, javob to'g'ri: nom va Content-Type soxtalashtiriladi, sarlavha baytlari esa yo'q)

## 2026-12-26 — So'rovlarni cheklash va rasm xavfsizligi
- **Faza / stage:** 4 (Stage 2)
- **Qaror / vaziyat:** Ochiq sahifalar IP bo'yicha daqiqada 120 so'rovga cheklandi (429). Rasm faqat JPEG/PNG/WebP, 500 KB gacha; SVG rad etiladi.
- **Nega:** Cheklov skriptlardan himoya qiladi, odamlarni to'smasligi uchun yuqori qo'yildi (markaz Wi-Fi sida bir IP bo'lishi mumkin). SVG ichiga skript yashirish mumkin.
- **Muqobil:** Tashqi kutubxona (cheklash uchun) yoki Pillow bilan rasmni to'liq ochib tekshirish. Hozir faqat sarlavha tekshiriladi, bu cheklov.
- **Tekshiruv savoli:** Nega cheklov hisoblagichi bir nechta gunicorn jarayonida aniq ishlamaydi?
- **Holat:** needs review

## 2026-12-26 — Til sozlamasi sonlarni o'zgartiradi (SVG da xato)
- **Faza / stage:** 4 (Stage 3)
- **Qaror / vaziyat:** Xaritadagi nuqta belgisi chizilmadi. Sabab: sayt tili o'zbekcha bo'lgani uchun Django shablonda 255.5 ni "255,5" qilib chiqargan, SVG esa faqat nuqtali son qabul qiladi. Xatoni testlar emas, brauzer konsoli topdi. Endi sonlar Python da tayyorlanadi va test yozilgan.
- **Nega:** Shablon sonlarni foydalanuvchi tiliga moslab yozadi (ko'rsatish uchun yaxshi), lekin kod, CSS yoki SVG kutadigan joyda bu xato beradi.
- **Muqobil:** Shablonda `|unlocalize` filtri. Ishlaydi, lekin unutish oson; Python da tayyorlash xavfsizroq.
- **Tekshiruv savoli:** Nega faqat testlarga ishonmasdan, sahifani brauzerda ham ochib konsolni ko'rdik?
- **Holat:** needs review

## 2026-12-26 — Xarita: JavaScript siz ham ishlaydigan qilib qurish
- **Faza / stage:** 4 (Stage 3)
- **Qaror / vaziyat:** Har zona do'kon kartochkasiga oddiy havola; JavaScript faqat ustiga ma'lumot oynasini qo'shadi. Pastda do'konlar ro'yxati ham bor.
- **Nega:** Skript yuklanmasa yoki telefonda zona kichik tuyulsa ham foydalanuvchi do'konga yetib oladi (progressive enhancement). Ro'yxat OQ 25 xavfining zaxirasi.
- **Muqobil:** Hammasini JavaScript bilan chizish (react-ga o'xshash): chiroyliroq animatsiya, lekin skript buzilsa sahifa bo'sh qoladi.
- **Tekshiruv savoli:** JavaScript o'chirilsa zonani bosganda nima bo'ladi va nega bu yaxshi?
- **Holat:** understood (14:03, javob to'g'ri: zona havola bo'lgani uchun JS siz ham do'kon sahifasiga o'tadi)

## 2026-12-26 — Sarlavhalar tartibi va o'lchash (Lighthouse)
- **Faza / stage:** 4 (Stage 4)
- **Qaror / vaziyat:** Lighthouse do'konlar sahifasida qulaylikni 98 qildi: h1 dan keyin to'g'ridan-to'g'ri h3 ishlatilgan edi. Kartochka sarlavhasini h2 qildik. Bosh sahifa va xarita 100 chiqdi.
- **Nega:** Ekranni o'qiydigan dasturlar sarlavhalar orqali sahifani o'qiydi; daraja tashlab ketilsa tuzilma chalkashadi. O'lchamasdan bunday kamchilik ko'rinmaydi.
- **Muqobil:** Qo'lda tekshirish; lekin asbob tez va takrorlanadigan. Eslatma: o'lchov lokal serverda, jonli Render saytida emas, shuning uchun jonli tezlik bunga teng emas.
- **Tekshiruv savoli:** Nega lokal serverdagi Lighthouse ballini jonli sayt tezligi deb aytib bo'lmaydi?
- **Holat:** understood (16:09, javob to'g'ri: lokal serverda tarmoq kechikishi, yuklama va real qurilmalar yo'q)

## 2026-12-26 — Dizaynda qo'lda chizilgan SVG va uni tekshirish
- **Faza / stage:** 4
- **Qaror / vaziyat:** Hero rasmi sifatida o'zim oddiy SVG chizdim (haqiqiy rasm yo'q). Birinchi urinishda rasm umuman ko'rinmadi: serverda fayl 200 bilan yuklangan, lekin faylning ichida XML izohda `--` bor edi, shuning uchun brauzer uni xato deb rad etdi. Endi barcha SVG fayllarni XML sifatida o'qib tekshiradigan test bor.
- **Nega:** Brauzer buzuq rasm uchun xato bermaydi: shunchaki fonni chizmaydi. "Fayl yuklandi" (200) va "fayl ishlaydi" turli narsalar; natijani ko'z bilan (skrinshot) va testda tekshirish kerak.
- **Muqobil:** Tayyor rasm (JPG) ishlatish: oddiyroq, lekin haqiqiy markaz rasmi yo'q va internetdagi rasmning litsenziyasi noma'lum.
- **Tekshiruv savoli:** Nega server 200 qaytargan bo'lsa ham rasm ko'rinmasligi mumkin va buni qanday tezda aniqlaymiz?
- **Holat:** needs review
