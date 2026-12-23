<h1 align="center">Mall Portal</h1>

<p align="center">
  Savdo markazi tashrif buyuruvchilari kerakli do'konni qavat xaritasi va qidiruv orqali tez topishi uchun veb-portal.<br>
  <sub>Versiya 0.0.0 · veb · Django, PostgreSQL, SVG xarita</sub>
</p>

<p align="center"><b>Holat: rejalashtirish tugadi, kod hali yozilmagan.</b> Jonli havola 0.1.0 da qo'shiladi. · <a href="#2-qism-dasturchilar-uchun">Dasturchilar uchun</a></p>

> **Demo.** Savdo markazi, do'konlar, qavat sxemalari va rasmlar o'ylab topilgan: haqiqiy ma'lumot yo'q (`docs/OPEN_QUESTIONS.md`, OQ 1–3). Har bir demo yozuv ma'lumotda "demo" deb belgilanadi.

---

# 1-qism: mahsulot

## Muammo

Savdo markaziga kelgan odam kerakli do'konni qidirib vaqt yo'qotadi: u qaysi qavatda va qayerdaligini bilmaydi, ko'pincha telefonda qidiradi. Markaz esa do'konlar va aksiyalar haqidagi ma'lumotni yangilab turishi kerak, aks holda sayt eskiradi.

Bu loyiha shu muammoni yagona onlayn joy bilan hal qilishni maqsad qiladi: do'kon nomi yoki kategoriya bo'yicha qidirish, qavat xaritasida do'konni ko'rish, aksiyalar va do'kon bilan bog'lanish. Ma'lumotni markaz administratori admin panel orqali yangilaydi.

## MVP da nima bo'ladi (reja, hali qurilmagan)

- Do'konni nom yoki kategoriya bo'yicha qidirish (o'zbek lotin, `o'` va `g'` ning yozilish variantlari bir xil topiladi).
- Qavat tanlash, xaritada do'kon zonasini bosish va qisqa ma'lumot oynasi.
- Do'kon kartochkasi: kategoriyalar, qavat, rasm, telefon va Telegram havolasi.
- Joriy aksiyalar ro'yxati (muddati o'tganlari yashiriladi).
- Telefonda (360 px dan) ishlaydi.
- Ikki rolli admin panel: bosh admin va kontent admin.

To'liq ro'yxat va muhimlik tartibi: [PRD](docs/PRD.md). MVP dan tashqarida: Telegram bot, do'kon egasi kabineti, onlayn to'lov, ilova va boshqalar.

---

# 2-qism: dasturchilar uchun

## Qanday tuzilgan (reja)

- **Django monolit**: sahifalar, kichik faqat o'qiydigan JSON va admin bitta ilovada.
- **PostgreSQL (Neon)**: do'konlar, qavatlar, zonalar, kategoriyalar, aksiyalar va do'kon rasmlari.
- **Xarita**: oddiy SVG, zonalar ko'pburchak sifatida.
- **Hosting**: Render Free (15 daqiqa trafiksiz qolsa uxlaydi, birinchi ochilish taxminan 1 daqiqa kutishi mumkin).

Batafsil: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## Ishga tushirish

Kod hali yo'q (0.0.0). Ishga tushirish yo'riqnomasi 0.1.0 da shu yerga yoziladi.

## Deploy

[docs/DEPLOY.md](docs/DEPLOY.md) (rollback bilan; 0.1.0 da to'ldiriladi).

## Hujjatlar

[PRD](docs/PRD.md) · [Arxitektura](docs/ARCHITECTURE.md) · [Bosqichlar](docs/STAGES.md) · [Qarorlar](docs/decisions.md) · [Ochiq savollar](docs/OPEN_QUESTIONS.md) · [Tadqiqot](docs/RESEARCH.md) · [Changelog](CHANGELOG.md) · [Nimani o'rgandim](PORTFOLIO.md)

<sub>Mohirdev end-to-end shabloni asosida qurilgan, `guide/README.md` ga qarang.</sub>
