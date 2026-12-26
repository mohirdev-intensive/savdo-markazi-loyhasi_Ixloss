# Deploy

> Faza 5. Boshqa odam shu fayl bo'yicha loyihani noldan ishga tushira olishi kerak.
> **Holat: 2026-12-25 da birinchi marta deploy qilindi** (https://savdo-markazi-loyhasi-ixloss.onrender.com). Tekshirilgan: `./build.sh`, `gunicorn config.wsgi:application`, `/health`, bosh sahifa Neon bazasidan ma'lumot o'qiydi. Render va Neon ekranlaridagi ayrim tugma nomlari to'liq tekshirilmagan: ular "TEKSHIRILMAGAN" deb qoldirilgan.

- **Jonli havola:** hali yo'q
- **Hosting:** Render (Free web service) + Neon (Free PostgreSQL)
- **Kerakli environment o'zgaruvchilar:** pastdagi jadval; namuna `.env.example` da. Haqiqiy qiymatlarni hech qachon repoga yozmang.

## Muhit o'zgaruvchilari (Render → Environment)

| O'zgaruvchi | Qiymat | Majburiy |
|---|---|---|
| `PYTHON_VERSION` | `3.13` (testlar shu versiyada o'tgan; Render hujjatiga ko'ra patch qismini tushirib qoldirish mumkin) | ha |
| `DJANGO_SECRET_KEY` | yangi tasodifiy kalit: `python -c "import secrets; print(secrets.token_urlsafe(50))"` | ha, standart qiymat yo'q |
| `DJANGO_DEBUG` | bo'sh qoldiring (o'chiq) | yo'q |
| `DJANGO_ALLOWED_HOSTS` | Render bergan manzil, masalan `nom.onrender.com` | ha |
| `DJANGO_CSRF_TRUSTED_ORIGINS` | `https://nom.onrender.com` (admin login formasi HTTPS orqasida ishlashi uchun) | ha |
| `DATABASE_URL` | Neon "connection string" (`postgresql://...`) | ha |
| `DJANGO_SUPERUSER_USERNAME`, `DJANGO_SUPERUSER_EMAIL`, `DJANGO_SUPERUSER_PASSWORD` | birinchi admin; **uchalasi ham shart**: email bo'lmasa foydalanuvchi YARATILMAYDI va build jimgina davom etadi (Django: "You must use --email with --noinput"). Build jurnalida "Superuser created successfully." qatorini tekshiring. Birinchi kirishdan keyin o'chirib tashlang | birinchi marta |
| `SEED_DEMO` | `1` bo'lsa demo ma'lumot yaratiladi (faqat demo qatorlar almashadi, haqiqiy ma'lumotga tegmaydi) | ixtiyoriy |
| `RESET_LOGIN_LOCKS` | `1` bo'lsa shu deploy paytida login bloklari tozalanadi (django-axes `axes_reset`). Faqat bir deploy uchun qo'ying, keyin o'chiring, aks holda har deploy himoyani nolga tushiradi | ixtiyoriy |

## Qadamlar

1. **Neon** (neon.com): akkaunt yarating, loyiha yarating, "connection string" ni nusxalang. Parolni chatga yoki repoga yozmang; uni to'g'ridan Render'ga qo'ying. Karta so'ralsa to'xtang (byudjet qoidasi, OQ 32).
2. **Render** (render.com): GitHub bilan kiring, reponi ulang, "Web Service" yarating, reja: **Free**. Karta so'ralsa to'xtang. TEKSHIRILMAGAN: ekrandagi maydon nomlari.
   - Build Command: `./build.sh`
   - Start Command: `gunicorn config.wsgi:application`
3. Yuqoridagi muhit o'zgaruvchilarini kiriting.
4. Deploy'ni ishga tushiring. `build.sh` ketma-ket: kutubxonalarni o'rnatadi, statik fayllarni yig'adi, migratsiyalarni bajaradi, rollarni yaratadi (`setup_roles`), so'ralsa admin va demo ma'lumotni yaratadi. Birorta qadam xato bersa, deploy to'xtaydi va eski versiya ishlashda qoladi.
5. **Tekshiruv:** `https://nom.onrender.com/health` → `{"status": "ok", "version": "<VERSION>"}` va versiya `VERSION` fayli bilan bir xil bo'lishi kerak.
6. `/admin/` ga kiring, "Bosh admin" va "Kontent admin" guruhlari borligini ko'ring. Birinchi kirishdan keyin `DJANGO_SUPERUSER_*` o'zgaruvchilarini Render'dan o'chiring.

## Rollback (oldingi ishlaydigan versiyaga qaytish)

- **Render'da:** oldingi deploy'ni qayta ishga tushirish (Render ishlatadigan tugma nomi TEKSHIRILMAGAN). Tadqiqotga ko'ra (docs/RESEARCH.md) faqat oxirgi 2 ta deploy'ga qaytish mumkin.
- **Git orqali:** buzuq commit'ni qaytaring (`git revert <commit>`) va `main` ga push qiling; Render yangi deploy qiladi.
- **Ogohlantirish:** rollback kodni qaytaradi, **migratsiyalarni qaytarmaydi**. Migratsiya sababchi bo'lsa, avval bazani zaxiradan tiklash yoki teskari migratsiya kerak. Shuning uchun migratsiyalarni eski kod ham ishlay oladigan qilib yozing.
- Rollbackdan keyin `/health` ni qayta tekshiring.

## Zaxira nusxa

- Demo ma'lumotni `SEED_DEMO=1` bilan qayta yaratish mumkin.
- Neon: dasturchi aytishicha bepul rejada bazani oxirgi 6 soat ichidagi holatga tiklash mumkin (rasmiy hujjat bilan tekshirilmagan, OQ 33). Undan eski ma'lumot uchun qo'lda eksport kerak.
- Topshirishdan oldin bazani qo'lda eksport qiling. Fayl ichida ma'lumot bor, uni **repoga qo'shmang**. Quyidagi buyruq umumiy `pg_dump` yo'riqnomasi bo'yicha yozilgan va Neon bilan bu loyihada **tekshirilmagan**. Kompyuteringizda PostgreSQL klient vositalari (`pg_dump`) o'rnatilgan bo'lishi kerak. Neon ulanish qatorini (parol bor) chatga yozmang, uni faqat o'z terminalingizdagi o'zgaruvchiga qo'ying:
  ```bash
  export DATABASE_URL='<Neon to'g'ridan-to'g'ri (pooler emas) qator>'   # tarixga tushmasligi uchun bu qatorni bevosita terminalga yozing
  pg_dump "$DATABASE_URL" --format=custom --file=savdo-backup-YYYY-MM-DD.dump
  ls -l savdo-backup-YYYY-MM-DD.dump        # fayl bo'sh emasligini tekshiring
  ```
  Tiklash (boshqa bo'sh bazaga): `pg_restore --no-owner --dbname="<yangi qator>" savdo-backup-YYYY-MM-DD.dump`. Tiklashni hali sinab ko'rmagansiz: bekap yaroqli ekanini tekshirish uchun uni bir marta bo'sh sinov bazasiga tiklab ko'ring.
- Rasmlar ham bazada saqlanadi, shuning uchun bitta eksport hammasini oladi.

## Ma'lum cheklovlar va tekshirilmagan narsalar

- **Uxlash:** Render Free servisi 15 daqiqa trafik bo'lmasa to'xtaydi, keyingi so'rovda ishga tushishi taxminan 1 daqiqa oladi ([Render Free](https://docs.render.com/free)). Neon ham bo'sh turganda uxlashi mumkin (OQ 33). Demo yoki topshirishdan oldin saytni oching va 1–2 daqiqa kuting.
- **Fayl tizimi doimiy emas:** server qayta ishga tushsa, fayllar yo'qoladi. Shu sababli rasmlar bazada saqlanadi (docs/decisions.md).
- **HTTPS sozlamalari:** `check --deploy` hozir ikkita ogohlantirish beradi: `SECURE_SSL_REDIRECT` va `SECURE_HSTS_SECONDS`. Ularni yoqmadik, chunki Render proxy'si HTTPS ma'lumotini Django'ga qanday uzatishi tekshirilmagan; noto'g'ri yoqilsa sayt cheksiz qayta yo'naltirishga tushishi mumkin. Birinchi deploy'dan keyin tekshirib, qaror qabul qilinadi.
- **Foydalanuvchi IP manzili** login cheklash uchun to'g'ri yetib keladimi, tekshirilmagan (OQ 39).
- **Python versiyasi:** `PYTHON_VERSION` berilmasa Render o'zining standart versiyasini ishlatadi ([hujjat](https://render.com/docs/python-version)); biz testlangan 3.13 ni aniq ko'rsatamiz.
- Render'ning Django qo'llanmasi: [render.com/docs/deploy-django](https://render.com/docs/deploy-django).

## Kirish muammolari (2026-12-25 tajribasidan)

- Build jurnalida `createsuperuser` bilan bog'liq qatorni qidiring: `Superuser created successfully.` (yaratildi), `WARNING: admin NOT created...` (uchta o'zgaruvchidan biri yo'q), `No DJANGO_SUPERUSER_* variables set` (hech biri berilmagan), `That username is already taken` (foydalanuvchi bor; parol o'zgaruvchisini keyin o'zgartirish parolni almashtirmaydi).
- "Keyinroq urin" (HTTP 429): 5 ta xato urinishdan keyin 15 daqiqa blok (django-axes). Kutish yoki bitta deploy uchun `RESET_LOGIN_LOCKS=1`.
- Jurnalda `staticfiles.W004 ... static does not exist` ogohlantirishi `static/` papkasi repoda bo'lmaganda chiqadi; `static/css` qo'shilgach yo'qoladi.
- Neon: `DATABASE_URL` uchun to'g'ridan-to'g'ri (direct) ulanish qatorini oling (hostda `-pooler` bo'lmasin). Neon hujjatiga ko'ra pooled ulanishda migratsiyalar xato berishi mumkin.
- Render domeni faqat harf, raqam va `-` dan iborat (`_` bo'lmaydi). `DJANGO_ALLOWED_HOSTS` ga faqat domen yoziladi (`https://` siz), `DJANGO_CSRF_TRUSTED_ORIGINS` ga `https://` bilan.
- Render sog'liq tekshiruvi ichki IP bilan keladi; `/health` Host tekshiruvidan oldin javob beradi (docs/decisions.md).
- Login tugmasini bosgach "CSRF verification failed" (HTTP 403) chiqsa: `DJANGO_CSRF_TRUSTED_ORIGINS` noto'g'ri yoki bo'sh. U `https://` + to'liq domen bo'lishi kerak (mahalliy sinovda to'g'ri qiymat bilan forma qabul qilindi, noto'g'ri yoki bo'sh qiymat bilan 403 chiqdi). Render proksi orqasida Django so'rovni HTTP deb ko'radi, shuning uchun brauzer yuborgan `Origin: https://...` shu ro'yxat bo'yicha tekshiriladi. Sahifa ochilib, faqat login 403 bersa sabab shu; butun sayt 400 bersa `DJANGO_ALLOWED_HOSTS`.
