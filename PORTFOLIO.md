# Portfolio: Mall Portal (Savdo markazi)

> Bu fayl muallifning o'z fikrlari asosida yozilgan; matnni tahrirlashda AI faqat uslubni sayqalladi, mazmunni o'zgartirmadi.

## 1. Bir jumlada
Mall Portal savdo markaziga kelgan tashrif buyuruvchilarga kerakli do'konni qavatlar va xarita bo'yicha tez topish, amaldagi aksiyalarni bir joyda ko'rish imkonini beradi va shu orqali ularning vaqtini tejaydi.

## 2. Havolalar
- Jonli sayt: https://savdo-markazi-loyhasi-ixloss.onrender.com (bepul reja: harakatsizlikdan keyin uxlaydi, birinchi ochilish taxminan 1 daqiqa)
- Repo: https://github.com/mohirdev-intensive/savdo-markazi-loyhasi_Ixloss
- Dizayn: `docs/design/reference-mockup.png` va `docs/readme/` dagi skrinshotlar
- Demo video (1–2 daqiqa): <keyin qo'shiladi>

## 3. Mening rolim va jarayon
Loyihaning g'oyasini, talablarini (PRD) va ish rejasini o'zim shakllantirdim. Keyin AI bilan birga tadqiqot o'tkazib, texnik reja tuzdim. AI kod, dizayn va yechim variantlarini taklif qildi, yakuniy qarorlarni esa o'zim qabul qildim.

Eng muhim qarorlarim:
- **Infratuzilma.** Umumiy budjetni 5 dollargacha cheklab, bepul va arzon xizmatlarni (Neon va Render) tanladim.
- **Admin paneldagi rollar.** Ikki rolni ajratdim: Bosh admin va Kontent admin.
- **Dizayn.** Saytni oddiy ro'yxat ko'rinishidan Tashkent City Mall uslubidagi premium ko'rinishga o'tkazdim.

## 4. Texnik qarorlar
| Qaror | Nima tanladim | Nega | Muqobil |
|---|---|---|---|
| Stack | Django monolit (serverda chizilgan sahifalar) | Admin, login va CSRF himoyasi tayyor; bitta loyiha va men biladigan til (Python, SQL); muddat 4 kun | Django API + React/Next.js (ikki loyiha, ikki deploy); to'liq Next.js (admin qo'lda yoziladi) |
| Ma'lumotlar bazasi | PostgreSQL, Neon Free | 1 GB, karta so'ramaydi, 30 kunlik cheklov yo'q | Render Postgres (30 kundan keyin tugaydi); Supabase (bir haftadan keyin to'xtatiladi) |
| Hosting | Render Free web service | Python serverni bepul ishga tushiradigan yagona variant, narxi 0 dollar | Railway (budjetning hammasini oladi); Vercel va Netlify; Cloudflare Pages (faqat statik) |

Batafsil: `docs/decisions.md`

## 5. Nimani o'rgandim (eng muhim bo'lim)
1. **Maxfiy kalitlarni `.env` da saqlash.** Avval kalitlarni kodga yaqin joyda saqlash xavfini unchalik o'ylamas edim. Endi maxfiy ma'lumotlar faqat muhit o'zgaruvchilarida turishi va repoga tushmaganini skanerlash orqali tekshirish muhimligini tushunaman. Loyihada: `.env.example`, `scripts/security_check.py` va har commitdan oldingi skaner.
2. **Rasmlarni birinchi baytlar (magic bytes) bo'yicha tekshirish.** Avval fayl kengaytmasi yoki nomi yetarli deb o'ylardim. Endi soxta yoki buzilgan fayllardan himoyalanish uchun fayl boshidagi baytlarga qarash kerakligini bilaman. Loyihada: `catalog/images.py`.
3. **Git merge konfliktlari.** Avval pull va push paytidagi konfliktlar chalkash tuyulardi. Endi qaysi faylda to'qnashuv borligini ko'rib, kerakli tomonni (`--theirs` yoki qo'lda) tanlab, tozalab yopishni tushunaman. Loyihada: lokal va bulutdagi `ai-log/` fayllarini birlashtirish.

## 6. AI bilan qanday ishladim
- Loyiha qanchaga tushdi: taxminan 28 soat (`ai-log/COSTS.md` bo'yicha); tokenlar va narx o'lchanmadi (`/cost` hech narsa ko'rsatmadi), aniq ma'lum xarajat 0 dollar
- Promptlar soni va o'rtacha baho: <`osish` buyrug'idan keyin> (`ai-log/PROGRESS.md`)
- Eng yaxshi promptim: dizaynni hal qilishda aniq ranglar va shriftlarni ko'rsatgan prompt. Aniq cheklovlar natijani oldindan taxmin qilinadigan qildi.
- AI xato qilgan joy: AI lokal Git'dagi merge konfliktini avval "past xavfli" deb baholadi. Keyin faylni tekshirib, bu baho noto'g'ri ekanini aniqladi va tuzatdi; men holatni `git status` bilan tasdiqladim. Shuningdek, dastlabki urinishlarda bosh sahifadagi rasm (hero) to'liq chizilmay qoldi; tekshiruv skrinshotlarida bu aniqlanib, tuzatildi.

## 7. Qiyinchiliklar
Eng qiyin qismi Git'dagi merge konfliktlari bo'ldi. Ularni bosqichma-bosqich tekshirib, ikkala tomonning yozuvlarini yo'qotmasdan birlashtirdim.

<!-- Jonli admin kirishi hal qilingandan keyin shu yerga qo'shiladi -->

## 8. Keyingi qadam
<o'zingiz yozasiz: qaysi bilim bo'shlig'ini keyingi loyihada to'ldirmoqchisiz>
