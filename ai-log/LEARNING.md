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
