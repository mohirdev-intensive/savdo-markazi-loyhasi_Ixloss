# Arxitektura

> **Versiya 0.1 · 2026-12-23 · Faza 3.** Dasturchi bilan bittadan savol-javob orqali tasdiqlangan qarorlar (`decisions.md`, 2026-12-23).
> **CONFIRMED** = dasturchi tasdiqlagan. **ASSUMPTION** = moslashuv uchun taxmin, real talab emas. **OQ n** = `OPEN_QUESTIONS.md` dagi n-qator.
> Hali kod yozilmagan (versiya 0.0.0).

## 1. Umumiy ko'rinish

```mermaid
flowchart LR
  X["Xaridor brauzeri"] -->|"HTML sahifalar"| W
  X -->|"JSON, faqat o'qish"| W
  A["Administrator brauzeri"] -->|"/admin, login"| W
  subgraph R["Render Free: bitta ilova"]
    W["Django monolit"]
  end
  W -->|"SQL"| N[("Neon PostgreSQL")]
```

- **Monolit (CONFIRMED):** bitta Django ilova sahifani ham, ma'lumotni ham, adminni ham beradi. Alohida frontend va alohida API loyihasi yo'q.
- Uch xil so'rov: (1) xaridorga HTML sahifalar, (2) qidiruv va xarita uchun kichik, faqat o'qiydigan JSON, (3) administrator uchun Django admin (yozish faqat shu yerda).
- Ma'lumotning hammasi bitta bazada, rasmlar ham (3.3 ga qarang).

## 2. Stack

| Qatlam | Texnologiya | Qaror (decisions.md, 2026-12-23) |
|---|---|---|
| Frontend | Django shablonlari (HTML) + oz miqdorda JavaScript (qidiruv, xarita); xarita oddiy SVG | "Map is plain SVG", "Django monolith" |
| Backend | Django (Python), monolit; kichik faqat o'qiydigan JSON | "Django monolith", "Small read-only JSON endpoints" |
| Database | PostgreSQL, Neon Free | "Neon PostgreSQL" |
| Hosting | Render Free (web xizmat) | "Render Free hosting" |
| Auth | Django auth: login va parol, sessiya; ikki rol; urinishlar cheklanadi | "Two admin roles" |
| Rasmlar | Bazada saqlanadi | "Images stored in the database" |

**Bepul tarif cheklovlari (manba: `RESEARCH.md` 4.2, 4.7, 8.4, tekshirilgan 2026-12-20; deploydan oldin qayta tekshiriladi):**
- Render Free: 15 daqiqa trafiksiz qolsa uxlaydi, uyg'onishi taxminan 1 daqiqa; fayl tizimi doimiy emas; orqaga qaytarish faqat oxirgi 2 ta deploy gacha.
- Neon Free: 1 GB har loyihaga, 100 CU-soat/oy, 5 daqiqa faolsizlikdan keyin uxlaydi, karta kerak emas.
- Render ning karta talabi va HTTPS: tekshirilmagan (OQ 32).

## 3. Ma'lumotlar modeli

### 3.1 Diagramma

```mermaid
erDiagram
  FLOOR ||--o{ ZONE : contains
  STORE ||--o{ ZONE : "occupies 1:N"
  STORE ||--o{ STORE_CATEGORY : has
  CATEGORY ||--o{ STORE_CATEGORY : groups
  STORE ||--o{ PROMOTION : offers
  FLOOR {
    bigint id PK
    string name
    int sort_order
    string plan_file
    bool is_demo
  }
  ZONE {
    bigint id PK
    bigint floor_id FK
    bigint store_id FK
    string label
    json shape
    bool is_demo
  }
  STORE {
    bigint id PK
    string name
    string slug UK
    text description
    string opening_hours
    string phone
    string telegram_url
    bytea photo_data
    string photo_type
    bool is_demo
    timestamp created_at
    timestamp updated_at
  }
  CATEGORY {
    bigint id PK
    string name
    string slug UK
    bool is_demo
  }
  STORE_CATEGORY {
    bigint id PK
    bigint store_id FK
    bigint category_id FK
  }
  PROMOTION {
    bigint id PK
    bigint store_id FK
    string title
    text terms
    date starts_at
    date ends_at
    bool is_demo
  }
  AUTH_USER {
    bigint id PK
    string username UK
    string password
    bool is_active
    bool is_staff
    timestamp last_login
    timestamp date_joined
  }
```

`AUTH_USER` va ikki rol (Django guruhlari) Django ning tayyor jadvallari; ular boshqa jadvallarga havola bilan bog'lanmaydi.

### 3.2 Bog'lanishlar va qoidalar

| Bog'lanish | Turi | Qoida | Holat |
|---|---|---|---|
| Do'kon ↔ kategoriya | N:M (`STORE_CATEGORY`) | Do'kon bir nechta kategoriyada bo'lishi mumkin; kategoriyada ko'p do'kon. (`store_id`, `category_id`) juftligi takrorlanmaydi | CONFIRMED (arxitektura taxmini, real talab emas) |
| Do'kon → zonalar | 1:N (`ZONE.store_id`) | Zona faqat bitta do'konga tegishli; do'konda bir yoki bir nechta zona bo'lishi mumkin, ular har xil qavatda ham bo'lishi mumkin | CONFIRMED (arxitektura taxmini) |
| Qavat → zonalar | 1:N | Zona bitta qavatga tegishli | ASSUMPTION |
| Do'kon → aksiyalar | 1:N | Aksiya bitta do'konga tegishli | CONFIRMED (PRD F8) |
| Zonasiz do'kon / do'konsiz zona | — | Zonasi yo'q do'kon mumkin (xaritada ko'rinmaydi, kartochkasida "xaritada belgilanmagan"); do'konsiz bo'sh zona mumkin emas (`store_id` majburiy) | ASSUMPTION, OQ 29 |

Natija: do'kon kartochkasidagi "qavat" do'konning o'zida saqlanmaydi, zonalar orqali olinadi (masalan, "1- va 2-qavat").

### 3.3 Maydonlar manbasi

| Maydon | Manba | Holat |
|---|---|---|
| `STORE.name`, `description`, `opening_hours`, `phone`, `telegram_url`, rasm | PRD F5 va TZ | `opening_hours` formati hozircha matn: OQ 30 |
| `STORE.photo_data`, `photo_type` | PRD F5 (1 ta rasm) va "Images stored in the database" qarori | `photo_data` ikkilik ma'lumot; hajmi va turi yuklashda cheklanadi (F6) |
| `STORE.slug`, `CATEGORY.slug` | F5 "do'konning o'z URL i bor" | Slug maydoni: ASSUMPTION |
| `PROMOTION.title`, `terms`, `ends_at`, `store_id` | PRD F8 | `starts_at`: ASSUMPTION |
| `is_demo` (hamma kontent jadvallarida) | PRD F11 | CONFIRMED (alohida belgilash); shakli ASSUMPTION |
| `ZONE.shape` | Zona ko'pburchagi nuqtalari (SVG koordinatalari, JSON) | Format ASSUMPTION |
| `FLOOR.plan_file` | Qavat rejasi SVG fayli (repoda statik fayl, demo reja o'zimiz chizamiz) | ASSUMPTION, OQ 28 |
| `sort_order`, `created_at`, `updated_at` | Standart yordamchi maydonlar | ASSUMPTION |

**Zona shakllari kim yaratadi (ASSUMPTION, OQ 36):** zona ko'pburchaklarini admin panelda chizmaymiz. Ular demo-ma'lumot skriptida (va qavat SVG faylida) beriladi; administrator faqat do'konni tayyor zonaga bog'laydi (F6: "qavat va xarita zonasiga bog'lash").

## 4. Asosiy oqimlar

### 4.1 Qidiruv va xaritada ko'rsatish (taklif, yo'l nomlari ASSUMPTION)

```mermaid
sequenceDiagram
  participant B as Brauzer
  participant D as Django
  participant P as PostgreSQL
  B->>D: GET /api/stores/?q=poyabzal
  D->>D: Matnni normallashtirish (o', g' variantlari)
  D->>P: Do'kon va kategoriya bo'yicha qidiruv
  P-->>D: Natija
  D-->>B: JSON (do'kon, qavatlar, zonalar)
  B->>D: GET /api/floors/1/zones/ (xarita)
  D-->>B: Zonalar (ko'pburchak nuqtalari)
  B->>B: SVG da zonani belgilash, bosilsa ma'lumot oynasi
```

### 4.2 Administrator do'kon qo'shadi

1. Administrator `/admin/` da login va parol bilan kiradi (urinishlar cheklanadi).
2. Do'kon formasi: nom, kategoriyalar (ko'p tanlash), tavsif, ish vaqti, telefon, Telegram, 1 ta rasm (tur va hajm tekshiriladi), tayyor zona(lar) tanlanadi.
3. Saqlanganda do'kon ommaviy sahifada va xaritada paydo bo'ladi. Demo yozuvlar adminda "demo" belgisi bilan ko'rinadi.

Ikkita admin bir do'konni bir vaqtda tahrirlasa, oxirgi saqlagan yutadi (Django admin umumiy xatti-harakati, bu loyihada sinalmagan). 10 adminda ehtimol kam; hal qilinmagan: OQ 34.

### 4.3 Rasm yuklash va ko'rsatish

Yuklashda: ruxsat etilgan tur va hajm tekshiriladi, rasm `STORE.photo_data` ga yoziladi. Ko'rsatishda: Django alohida yo'l orqali rasmni bazadan o'qib beradi; brauzer keshi uchun sarlavhalar qo'yiladi (ASSUMPTION). Hajm chegarasi (taklif: 500 KB, ASSUMPTION) Stage 2 da aniqlanadi.

### 4.4 Aksiyalar

Faol aksiya: `starts_at` (agar bor) ≤ bugun ≤ `ends_at`. Muddati o'tgan aksiya ro'yxatda ko'rinmaydi (F8).

### 4.5 Yo'llar ro'yxati (taklif; ASSUMPTION, har bosqichda aniqlanadi)

| Yo'l | Nima beradi |
|---|---|
| `/` | Bosh sahifa (F1) |
| `/stores/`, `/stores/<slug>/` | Katalog va do'kon kartochkasi (F2, F5) |
| `/map/` | Xarita sahifasi (F4) |
| `/promotions/` | Aksiyalar (F8) |
| `/api/stores/`, `/api/floors/`, `/api/floors/<id>/zones/` | Faqat o'qiydigan JSON |
| `/media/stores/<id>/photo` | Do'kon rasmi (bazadan) |
| `/admin/` | Django admin (F6) |
| `/health` | 200 va versiya (AGENTS.md talabi) |

## 5. Xavfsizlik

Dasturchi 2026-12-23 da tasdiqlagan ro'yxat (11-savol):

| Chora | Manba |
|---|---|
| Parol va kalitlar kodda emas, `.env` da (repoda faqat bo'sh `.env.example`); Render da muhit o'zgaruvchilari | AGENTS.md |
| Login va ommaviy yo'llarda (qidiruv, JSON) so'rovlar sonini cheklash. Kutubxona hali tanlanmagan, tekshiriladi | AGENTS.md, PRD F6, OQ 31 |
| Kiruvchi matnni tekshirish; SQL ni qo'lda yig'ishmaslik | AGENTS.md |
| Rasm yuklashda tur va hajmni tekshirish | PRD F6 |
| Auth va ommaviy yo'llarni deploydan oldin boshqa sessiyada yoki boshqa vositada tekshirish, topilganini yozish | AGENTS.md |
| `GET /health` va deploydan keyingi tekshiruv | AGENTS.md |
| Django ning tayyor himoyasi (parol xeshlash, CSRF, shablonda matnni xavfsiz chiqarish) | Taklif; Django umumiy imkoniyati, bu loyihada sinalmagan |
| Ishlab chiqarishda `DEBUG` o'chirilgan; HTTPS Render orqali | Taklif; Render HTTPS tekshirilmagan (OQ 32) |

**Rollar (CONFIRMED):** bosh admin (adminlar, qavatlar, zonalar, kategoriyalarni boshqaradi) va kontent admin (faqat do'kon va aksiyalar). Kim qaysi rolda: OQ 35. Xaridorda akkaunt yo'q (OQ 13).

**Bekap (CONFIRMED):** demo ma'lumot skriptdan qayta yaratiladi; topshirishdan oldin bazaning qo'lda eksporti. Haqiqiy ma'lumot paydo bo'lsa, avtomatik bekap kerak. Neon ning o'z tiklash imkoniyati tekshirilmagan (OQ 33).

### 5.1 Xavfsizlik tekshiruvi natijasi (2026-12-26, 0.3.0 + aksiyalar sahifasi)

Tekshirdi: shu kodni yozgan AI sessiyasi, Django test mijozi bilan, `DEBUG` o'chirilgan holda, SQLite da. Bu AGENTS.md talab qilgan **mustaqil sharh emas** (u hali ochiq: kodni yangi sessiyada yoki boshqa vositada ko'rib chiqish kerak).

| Tekshiruv | Natija |
|---|---|
| Hamma ochiq yo'lda POST, PUT, PATCH, DELETE | 405 (faqat GET) |
| `q`, `category`, `store`, `floor` ga SQL, `<script>`, `{{7*7}}`, `%00`, 10 000 belgi, 30 xonali son | 5xx yo'q; matn ekranlangan |
| Katta yoki manfiy ID (`/media/stores/999...9/photo`, `/stores/999...9/`) | 404, 500 emas |
| `/.env`, `/db.sqlite3`, `/.git/config`, `/requirements.txt`, `/static/../manage.py` | 404 |
| Admin yo'llari kirishsiz | 302 (login sahifasiga) |
| Noto'g'ri `Host` sarlavhasi | 400; `/health` faqat o'zi istisno |
| Sarlavhalar | X-Frame-Options DENY, nosniff, Referrer-Policy same-origin, COOP same-origin |
| Cookie (HTTPS) | csrftoken Secure, SameSite Lax |
| `check --deploy` | faqat W004 (HSTS) va W008 (SSL yo'naltirish): ataylab o'chirilgan, proksi xatti-harakati tekshirilmaguncha (decisions.md) |

Ma'lum bo'shliqlar: Content-Security-Policy sarlavhasi yo'q; HSTS va HTTPS yo'naltirish o'chiq; so'rov cheklovi bitta jarayon xotirasida (OQ 39: Render ortida haqiqiy IP tekshirilmagan); rasm faqat sarlavha bo'yicha tekshiriladi; jonli saytda hujum sinovi o'tkazilmagan.

## 6. Papkalar tuzilmasi (taklif, ASSUMPTION; Stage 1 da aniqlanadi va tushuntiriladi)

```
config/            sozlamalar, asosiy URL lar, wsgi
catalog/           modellar, admin, ko'rinishlar, JSON, testlar
  management/commands/seed_demo.py   demo ma'lumot skripti
templates/         HTML shablonlar
static/            css, js, plans/ (qavat SVG fayllari)
docs/              hujjatlar
.env.example       bo'sh qiymatlar
manage.py, requirements.txt
```

## 7. Ma'lum cheklovlar va xavflar

| Xavf | Ta'siri | Javob |
|---|---|---|
| Bepul hosting uxlaydi (Render) va baza uxlaydi (Neon) | Birinchi ochilish sekin: Render ~1 daqiqa (manba), Neon uyg'onishi o'lchanmagan | README da ochiq aytiladi; deploydan keyin o'lchanadi |
| Rasmlar bazada | Neon 1 GB limitidan joy oladi | Hajm chegarasi; minglab rasm bo'lsa tashqi saqlashga o'tiladi (decisions.md "Revisit when") |
| SVG xarita telefonda kichik zonani bosish qiyin | F4 ning asosiy tajribasi | Xarita prototipi erta (OQ 25), kerak bo'lsa zona hajmi va ro'yxat zaxirasi |
| 26-dekabr juda zich | Muddatga sig'maslik | `STAGES.md` da nazorat nuqtasi va kesish tartibi |
| Bepul tarif shartlari o'zgarishi | Hosting yoki baza ishlamay qolishi | Deploydan oldin qayta tekshirish |
