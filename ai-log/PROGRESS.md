# O'sish hisoboti (Progress)

> `osish` buyrug'i bilan AI yangilaydi (`python3 scripts/prompt_stats.py` natijasi asosida). Oxirgi yangilanish: 2026-12-26 21:54.
> Baholarni AI qo'ygan (AGENTS.md rubrikasi bo'yicha); ular taxminiy, qat'iy o'lchov emas.

## Prompt baholari
| Sana | Promptlar | O'rtacha | Aniqlik | Kontekst | Maqsad | Cheklovlar |
|---|---|---|---|---|---|---|
| 2026-12-17 | 7 | 4.0 | 4.3 | 4.4 | 3.9 | 3.6 |
| 2026-12-20 | 13 | 4.0 | 3.8 | 3.9 | 4.2 | 4.2 |
| 2026-12-23 | 38 | 3.7 | 3.8 | 3.5 | 3.7 | 3.1 |
| 2026-12-25 | 19 | 3.3 | 3.7 | 3.3 | 3.3 | 2.5 |
| 2026-12-26 | 14 | 3.9 | 4.1 | 3.6 | 4.3 | 3.6 |

**Jami:** 91 ta prompt · umumiy o'rtacha 3.7/5 · birinchi kun 4.0 → oxirgi kun 3.9 (2026-12-26 hisoboti 14 ta prompt asosida, kun hali tugamagan).

**Tendensiya:** o'rtacha deyarli o'zgarmagan (4.0 → 3.9). 25-dekabrda eng past (3.3), asosan "Cheklovlar" (2.5) tufayli: qisqa buyruqlarda stack, muddat yoki "nimaga tegmaslik" aytilmagan. 26-dekabrda "Maqsad" 4.3 ga ko'tarildi: dizayn so'rovi kabi promptlarda 7 ta aniq band, cheklovlar va "commitdan oldin so'ra" bor edi.

**Eng kuchsiz o'lcham:** Cheklovlar (butun davrda 2.5–4.2, eng past 25-dekabrda). Ko'p promptda "nimaga tegmaslik", muddat va chegaralar yozilmagan.

**Bir maslahat:** har promptga bitta jumla qo'shing: "Qilmaslik kerak: ..." (masalan: "scripts/ ga tegma, commit qilma"). Bu "Cheklovlar" bahosini eng tez ko'taradi.

## O'rganilgan mavzular
- Jami: 27 · understood: 4 · needs review: 23
- Understood: PROTECT va CASCADE; magic bytes bilan fayl tekshiruvi; JS siz ishlaydigan havola; lokal Lighthouse cheklovi.
- Ko'p yozuv "needs review" holatida: `savol` buyrug'i bilan ularni bittadan tekshirish kerak.

## Bosqichlar
- Qurilgan stage'lar: 4 (Stage 1–4, VERSION 0.4.0)
- Stage 1 (0.1.0): jonli admin tekshiruvi va teg `v0.1.0` hali qolgan (admin login ishlamayapti).
- Stage 4: mustaqil xavfsizlik tekshiruvi, haqiqiy telefonda test, Render uyg'onish vaqti, bazani qo'lda eksport, SUBMISSION.md hali bajarilmagan.
- Git teglari: `v0.3.0` va `v0.4.0` cloud'da yaratilgan, GitHub'ga yuborilmagan.
- Testlar: 106 ta, hammasi o'tadi. Xarajat: aniq ma'lum $0.00 (byudjet $5.00); tokenlar va narx Unknown.
