<h1 align="center">Mall Portal</h1>

<p align="center">
  Savdo markazi tashrif buyuruvchilari kerakli do'konni qavat xaritasi va qidiruv orqali tez topishi uchun veb-portal.<br>
  <sub>Versiya 0.4.0 · veb · Django, PostgreSQL, SVG xarita</sub>
</p>

<p align="center"><b>Holat: 0.4.0 (Stage 1–4: katalog, qidiruv, do'kon kartochkasi, qavat xaritasi, aksiyalar, yangi dizayn) tayyor; topshirish oldidan tekshiruvlar davom etmoqda.</b> Jonli havola: <a href="https://savdo-markazi-loyhasi-ixloss.onrender.com">savdo-markazi-loyhasi-ixloss.onrender.com</a> (bepul reja: harakatsizlikdan keyin uxlaydi, birinchi ochilish taxminan 1 daqiqa). · <a href="#2-qism-dasturchilar-uchun">Dasturchilar uchun</a></p>

> **Demo.** Savdo markazi, do'konlar, qavat sxemalari va rasmlar o'ylab topilgan: haqiqiy ma'lumot yo'q (`docs/OPEN_QUESTIONS.md`, OQ 1–3). Har bir demo yozuv ma'lumotda "demo" deb belgilanadi.

---

# 1-qism: mahsulot

## Muammo

Savdo markaziga kelgan odam kerakli do'konni qidirib vaqt yo'qotadi: u qaysi qavatda va qayerdaligini bilmaydi, ko'pincha telefonda qidiradi. Markaz esa do'konlar va aksiyalar haqidagi ma'lumotni yangilab turishi kerak, aks holda sayt eskiradi.

Bu loyiha shu muammoni yagona onlayn joy bilan hal qilishni maqsad qiladi: do'kon nomi yoki kategoriya bo'yicha qidirish, qavat xaritasida do'konni ko'rish, aksiyalar va do'kon bilan bog'lanish. Ma'lumotni markaz administratori admin panel orqali yangilaydi.

## MVP da nima bor (0.4.0 gacha qurilgan)

- Do'konni nom yoki kategoriya bo'yicha qidirish (o'zbek lotin, `o'` va `g'` ning yozilish variantlari bir xil topiladi).
- Qavat tanlash, xaritada do'kon zonasini bosish va qisqa ma'lumot oynasi.
- Do'kon kartochkasi: kategoriyalar, qavat, rasm, telefon va Telegram havolasi.
- Aksiyalar sahifasi: joriy aksiyalar va "Tez orada" bo'limi (muddati o'tganlari yashiriladi).
- Telefonda (360 px dan) ishlaydi.
- Ikki rolli admin panel: bosh admin va kontent admin.

To'liq ro'yxat va muhimlik tartibi: [PRD](docs/PRD.md). MVP dan tashqarida: Telegram bot, do'kon egasi kabineti, onlayn to'lov, ilova va boshqalar.

---

# 2-qism: dasturchilar uchun

## Qanday tuzilgan

- **Django monolit**: sahifalar, kichik faqat o'qiydigan JSON va admin bitta ilovada.
- **PostgreSQL (Neon)**: do'konlar, qavatlar, zonalar, kategoriyalar, aksiyalar va do'kon rasmlari.
- **Xarita**: oddiy SVG, zonalar ko'pburchak sifatida; JavaScript siz ham zona do'kon sahifasiga havola bo'lib ishlaydi.
- **Hosting**: Render Free (15 daqiqa trafiksiz qolsa uxlaydi, birinchi ochilish taxminan 1 daqiqa kutishi mumkin).

Batafsil: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## Ko'rinishi

![Bosh sahifa: telefon va kompyuter](docs/readme/home.png)

Telefonda (360 px): kategoriya filtri, do'kon kartochkasi, qavat xaritasi va aksiyalar:

![Do'konlar, kartochka, xarita, aksiyalar](docs/readme/pages.png)

Lighthouse (mobil sozlama, lokal server, 2026-12-26): bosh sahifa va xarita bo'yicha unumdorlik, qulaylik, eng yaxshi amaliyotlar va SEO 100/100/100/100. Do'konlar sahifasida qulaylik 98 chiqdi (sarlavha tartibi), tuzatildi, qayta o'lchanmagan. Jonli (Render) saytda o'lchanmagan.

## Ishga tushirish

Python 3.13 va Git kerak. Qadamlar (Windows'da `source .venv/bin/activate` o'rniga `.venv\Scripts\activate`):

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env     # DJANGO_SECRET_KEY ni to'ldiring (buyruq .env.example ichida yozilgan)
python manage.py migrate
python manage.py setup_roles
python manage.py seed_demo          # 30 ta namuna do'kon
python manage.py createsuperuser
python manage.py runserver          # http://127.0.0.1:8000/ va /admin/
python manage.py test               # 95 ta test
```

## Deploy

[docs/DEPLOY.md](docs/DEPLOY.md) (rollback bilan).

## Hujjatlar

[PRD](docs/PRD.md) · [Arxitektura](docs/ARCHITECTURE.md) · [Bosqichlar](docs/STAGES.md) · [Qarorlar](docs/decisions.md) · [Ochiq savollar](docs/OPEN_QUESTIONS.md) · [Tadqiqot](docs/RESEARCH.md) · [Changelog](CHANGELOG.md) · [Nimani o'rgandim](PORTFOLIO.md)

<sub>Mohirdev end-to-end shabloni asosida qurilgan, `guide/README.md` ga qarang.</sub>
