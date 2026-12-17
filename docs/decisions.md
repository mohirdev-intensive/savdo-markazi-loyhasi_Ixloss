# Decisions

Every decision someone could question later: a library, database, architecture,
hosting, data format, or an approach tried and rejected. Newest first.
Never edit an old entry: add a new one that supersedes it and say so.

<!--
## YYYY-MM-DD — <the decision, one line>
Why: <the reason, with the number or evidence that settled it>
Rejected: <alternatives and why not>
Revisit when: <the condition that would change it>
-->

## 2026-12-17 — Demo data is flagged separately from real data
Why: There are no real floor plans, store list or photos (OQ 1–3), so every store, map and image in the MVP is invented. The developer asked that demo data be marked apart from real data, so nobody mistakes the portfolio demo for the client's real information.
Rejected: Mixing demo and real records without a marker: a later real import could not tell them apart.
Revisit when: the client supplies real data. Then demo records are removed or replaced.

## 2026-12-17 — MVP is Uzbek (Latin) only, but built so Russian and English can be added later
Why: The developer decided (OQ 12). One language keeps the 1–2 week scope realistic; the client's TZ asks for Uzbek and Russian, so the structure must not lock texts into one language.
Rejected: Uzbek and Russian from day one (as in the TZ): doubles texts and search work. Hard-coding Uzbek texts: makes adding languages expensive.
Revisit when: the client confirms the languages and the MVP is done.

## 2026-12-17 — MVP includes store photos and a simple promotions list; professional video moves to stage 2
Why: The developer decided (OQ 11). Photos and a plain promotions list serve priority 3 (reputation) at low cost. Video was left out of the MVP list; it is also heavy for mobile, which clashes with the Lighthouse ≥ 80 target (our reading, the developer gave no reason).
Rejected: Promotions as a full module with banners and automation (TZ): too large for 1–2 weeks. Drone/professional video in the MVP: heavy and not needed to find a store.
Revisit when: the MVP is done early or the client supplies professional video.

## 2026-12-17 — Postponing store self-update (priority 2) is accepted by the developer as a temporary MVP decision
Supersedes the entry "Priority 2 (stores update their own data) is postponed to stage 2" below, which was only a proposal.
Why: The developer confirmed (OQ 10): in the MVP the mall administrator manages all stores and their data in the admin panel; store owners' own management comes in stage 2. It stays marked ASSUMPTION in the PRD because it is temporary.
Rejected: Giving store owners accounts in the MVP: needs roles, moderation and permissions per store, too large for 1–2 weeks.
Revisit when: stage 2 starts (Telegram bot for store owners).

## 2026-12-17 — MVP scope: store finder + map + minimal admin; no bot, tenant cabinet, analytics, 2FA, marketplace, payments
Why: The developer ranked "visitors find a store fast via map and search" first, and the delivery window is 1–2 weeks, while the client's TZ is estimated at 8–13 weeks. Cutting everything not needed for priority 1 keeps the product shippable.
Rejected: Full TZ MVP (bot, tenant cabinet, analytics, 2FA): does not fit 1–2 weeks. Telegram bot for visitors: the developer wants the bot for store owners later, and visitors can use phone/Telegram links on the site.
Revisit when: the client confirms the budget and timeline (OQ 5), or the MVP is done early and priority 2 (store self-update) can be started.

## 2026-12-17 — Priority 2 (stores update their own data) is postponed to stage 2; in the MVP the mall staff enter all data in the admin panel
Why: Both ways for stores to self-update (Telegram bot, tenant cabinet) were removed from the MVP, so in v1 only a mall admin can change store data. This is an ASSUMPTION marked in the PRD (OQ 10).
Rejected: Giving stores admin accounts in the MVP: needs roles, moderation and per-store permissions (client's TZ), too large for 1–2 weeks.
Revisit when: the developer disagrees (OQ 10) or time is left after the MVP.
