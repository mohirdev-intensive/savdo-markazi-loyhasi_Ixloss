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



## 2026-12-26 — Invented demo logos for the 30 demo stores, a JPEG hero banner and a separate request limit for photos (ASSUMPTION until confirmed; supersedes the hero and store-photo points of the redesign entry below)
Why: the developer asked (17:00) for a logo or picture on every store and a banner; the mall has no real images (OQ 40) and found images have unknown licences, so I drew them: `catalog/demo_art/make_art.py` (Pillow, dev tool only) writes 30 logos (800x600 JPEG, 17-20 KB each, project palette, a category shape plus the store code such as "B2") and `static/img/hero.jpg` (55 KB; replaces hero.svg). The JPEGs are committed, so `seed_demo` just reads them and the site needs no new library. Demo logos are in the demo rows only (`is_demo`), real stores are untouched; `SEED_DEMO=1` on Render re-seeds the live demo data with them. Found while testing: one store list page now asks for 30 photos, and with photos on the same counter as pages (120 per minute per IP) a visitor was answered 429. Photos now have their own counter, 600 per minute (`THROTTLE_PHOTO_LIMIT`), and a test covers it.
Rejected: stock photos from the internet (licence unknown, not the real mall); adding Pillow to the site's requirements (not needed at run time); raising the one shared limit (it would also loosen the limit on pages and JSON).
Revisit when: real logos and photos exist (upload them in the admin; the demo ones are removed with the demo data), or when OQ 39 shows the real visitor IP behind Render.

## 2026-12-26 — UI redesign toward a premium mall look: CSS and templates only (ASSUMPTION until the developer confirms)
Why: the developer asked for it (16:30). No model, view logic or URL changed, so the 103 tests still pass; palette values are unchanged. Choices I made and the developer has not yet confirmed:
- Fonts: system stacks only. Headings use a serif stack (Iowan Old Style / Palatino / Georgia), body uses Inter only if it is installed, otherwise system-ui. This keeps the earlier "no external fonts" decision; self-hosting Inter later would give the same look on every device.
- Hero picture: an invented abstract building drawn as `static/img/hero.svg` (2 KB), because no real photo of the mall exists (OQ 40). To use a real photo, add `static/img/hero.jpg` and change `--hero-image` in `site.css`. This partly brings back cut feature F9 as a design element, not as a managed gallery.
- No language button in the header: the MVP is Uzbek only (F10). The right zone holds search and an "Aksiyalar" button.
- Store card, cover and promo banner reuse the one store photo; without a photo they show initials on a coloured block. No new model fields.
- "News" block: there is no news model, so only promotions are shown. A news feed would be new scope.
- Gallery block (`_gallery.html`) is built but hidden until a store has more than one photo (F5b is cut).
- Fix found on the way: home, promotions and store pages no longer load photo bytes for stores (`defer("store__photo_data")`); a test guards it.
Rejected: web fonts from a CDN (privacy, extra requests, breaks the earlier rule); a stock photo from the internet (licence unknown, not the real mall); copying tcmall.uz's styling (the fetch returned only its structure, so I could not read its fonts or colours).
Revisit when: the mall gives its real name, logo, photos and brand colours (OQ 40).

## 2026-12-26 — Promotions page also lists not-yet-started promotions as "coming soon" (CONFIRMED by the developer, 16:09; supersedes the entry below on future promotions)
Why: the developer asked for promotions that have not started to be shown as "Tez orada". They appear in a separate section under the running ones on `/promotions/`, soonest start first, with the text "from <date> until <date>". The home page and the store card still show only running promotions, so a visitor never mistakes an upcoming offer for a current one. Expired promotions stay hidden (PRD F8). A promotion starting today counts as running.
Rejected: mixing them into the running list (misleading); showing them on the home page and store card (not asked for, would blur "current").
Revisit when: the mall wants a "coming soon" strip on the home page.

## 2026-12-26 — Promotions page shows only running promotions, soonest ending first (ASSUMPTION until the developer confirms)
Why: PRD F8 says an expired promotion is hidden but is silent about promotions that have not started. I hide those too, so a visitor never sees an offer they cannot use yet, using the same rule as the home page (`current_promotions`): no start date or start today or earlier, and end date today or later. The last day still shows. Ordering by end date puts the offers about to disappear first.
Rejected: showing future promotions as "coming soon" (not asked for, more states to explain); showing expired ones greyed out (PRD says hidden).
Revisit when: the mall wants to announce promotions in advance.

## 2026-12-26 — Stage 3 map: server-drawn SVG zones, links first, popup as an add-on (ASSUMPTION until the developer confirms)
Why: (1) `/map/?floor=<id>&store=<slug>` draws the zones of one floor as SVG `<a>` links to the store cards, so the map works even if JavaScript fails; `static/js/map.js` only replaces the jump by a popup under the map (under, not floating, so a thumb does not hide it on a phone). (2) The selected store is shown by colour (orange), a thick outline and a dot, so it does not depend on colour alone (OQ 14 wording). (3) OQ 25 fallback is built in: a list of the floor's stores under the map, each linking back to the map with that store selected. (4) All floors share one coordinate space of 1000 x 500 (ASSUMPTION); a zone shape is accepted only if it is at least 3 [x, y] numbers inside it, checked in the admin form and again before drawing, so admin input never reaches the SVG unchecked. (5) Demo plans are three invented SVG files in `static/plans/` named by `Floor.plan_file` (the OQ 28 assumption); they hold only an outline and a corridor, the zones come from the database. (6) A browser run found that the Uzbek locale prints 255.5 as "255,5" in templates, which SVG rejects; the numbers are now prepared in Python with a decimal point, and a test guards it.
Rejected: Leaflet or a map service (see the 2026-12-23 map entry); a popup only with JavaScript (breaks without it); drawing zones in the browser from the JSON API (more code, no benefit now).
Revisit when: a real floor plan with another size or proportion arrives (OQ 36), a real phone shows zones are too small (then bring back F4b, zoom), or the head admin finds typing JSON points too hard (then a click-to-draw editor).

## 2026-12-26 — Stage 2 design choices: texts, search, request limit, photo checks (ASSUMPTION until the developer confirms)
Why: (1) Texts (F10): `catalog/texts.py` holds every visible string keyed by language, templates use `{% t "key" %}`; a test fails if a template uses a missing key. Adding Russian or English later means one more block, no template edits. (2) Search (F3): done in Python on normalised text (all apostrophe variants become `'`, case folded, every word must match the name or a category name), because SQLite and PostgreSQL compare such characters differently; fine for a few hundred stores. A test found that NFKC turns the acute accent into "space + mark", so the replacement runs before NFKC. (3) Request limit: a small fixed window per IP in Django's cache, 120 requests per minute (settings `THROTTLE_LIMIT`), 429 for pages and JSON, `/health` exempt. (4) Photos: the type is read from the first bytes (JPEG, PNG, WebP only; SVG refused because it can carry scripts), size limit 500 KB, served with `nosniff`; the photo bytes are never loaded in lists. (5) Phone and Telegram link are validated in the admin form, no model change.
Rejected: a translation framework (gettext), too heavy for one language; database-side search, inconsistent across the two databases; a rate-limit package, more dependencies for a simple need; SVG uploads.
Revisit when: the catalogue passes a few thousand stores (search), the app runs with several gunicorn workers (the cache counter is per process, OQ 39 covers the real client IP), or the mall asks for several photos (F5b).

## 2026-12-26 — F9, F4b and F5b are cut from the MVP; they can be added later (CONFIRMED by the developer, 12:40)
Why: at the checkpoint the remaining plan (Stages 2 to 4, about 13 to 16 hours by unmeasured estimates) did not fit the 8 to 9 hours of the submission day. The three items were already "if time remains" items and no Must work, built or planned, depends on them. How to add them later without rework: F9 is one `<img>` in the hero and a file in `static/`; F4b: the zone shapes are stored as JSON in SVG coordinates and the map is plain SVG, so zoom and pan can come from changing the `viewBox` in the browser (or Leaflet CRS.Simple, see the 2026-12-23 map entry); F5b: one photo lives in `Store.photo_data`, a gallery needs a new `StorePhoto` table and a data migration of the existing photo, nothing else changes.
Rejected: cutting a Must item (not approved by the developer).
Revisit when: Stages 2 to 4 finish before the deadline, or the phone test shows that small zones cannot be tapped (then F4b moves back to Must).

## 2026-12-25 — build.sh reports a partial admin setup loudly and can clear login lockouts on request (CONFIRMED by the developer: "build.sh ni tuzat")
Why: the live site had no admin user and the developer was locked out by django-axes. The Render build log of commit 42d7720 shows no `createsuperuser` line at all, which means `DJANGO_SUPERUSER_USERNAME` or `_PASSWORD` was missing in that build. Locally, with the email missing, Django refuses to create the user (`You must use --email with --noinput`) and the old `|| echo` hid it. Now: nothing set prints a note; a partial set prints a WARNING naming the three variables; all three run `createsuperuser` and a failure (for example "username already taken") prints Django's own message plus a note, without failing the build. New `RESET_LOGIN_LOCKS=1` runs `axes_reset` during that deploy (Render Free's shell access was not verified, so a redeploy is the only unlock path I know). Tested locally in five cases; after the reset the correct password signs in (302) where it had been refused (429).
Rejected: a default email such as admin@example.com (it would hide that a variable is missing); resetting locks on every deploy (it would silently weaken the login limit); failing the build when the admin step fails (an existing user would break every redeploy).
Revisit when: Render Free's shell turns out to be available, or the admin accounts are created in another way.

## 2026-12-25 — Page background: a warm tint instead of #F8FAFC (CONFIRMED, supersedes the background value in the front-end entry below)
Why: the developer compared four screenshots (current, soft blue-grey, blue hero, warm) and chose the warm one "a little deeper, not much" at 21:22. Values: `--bg` #FFF1E3, hero gradient from #FFE2C2 to `--bg`, cards stay white so they stand out from the page. Contrast computed by script: text 13.2:1, muted text 5.6:1 (5.3:1 at the top of the hero), blue headings 9.3:1; all above the 4.5:1 minimum.
Rejected: the soft blue-grey background and the blue hero (the hero would merge with the blue header).
Revisit when: the stakeholder supplies brand colours (OQ 40).

## 2026-12-25 — Home page `/` composed from the mockup: hero, category cards, current promotions, facts strip (ASSUMPTION)
Why: the mockup (`docs/design/reference-mockup.png`) gives layout only; its labels ("Background", "Text") are palette roles, not content. So the section contents are mine: categories and promotions are read from the database, the hero wording and the strip text are placeholders. A promotion is "current" when it has started (or has no start date) and ends today or later, in Asia/Tashkent. Menu links point to sections of this page because the store list, search, map and store card do not exist yet.
Rejected: menu links to pages that are not built (they would answer 404 on the live site).
Revisit when: Stage 2 adds the store list, search and store card (the menu then points to them) and the developer confirms the texts (OQ 40).

## 2026-12-25 — Front end: plain hand-written CSS, mobile first, four-colour palette, layout from the developer's mockup (CONFIRMED)
Why: the developer chose plain CSS at 21:08 and gave the palette: main #1E3A8A, accent #F97316, background #F8FAFC, text #1F2937, with a mockup to follow (blue top bar, centred hero, cards, dark footer). Plain CSS adds no build step on Render and keeps the "premium" look (PRD) in our hands. Details I chose and the developer has not yet seen: dark text on orange buttons, because white on #F97316 is 2.80:1 (below the WCAG AA 4.5:1) while #1F2937 on it is 5.24:1 (ratios computed by script on 2026-12-25; every other pair is above 5.7:1); a system font stack, so no external font request (helps the Lighthouse >= 80 target); one small JS file only for the phone menu, which stays visible without JavaScript. Checked in Chrome at 360 px and 1280 px: no horizontal scroll, no failed requests.
Rejected: Bootstrap (every site looks alike, hard to get the "premium" look); Tailwind (needs a Node build step in the deploy, more to explain and to break with 2 working days left).
Revisit when: the stakeholder supplies a logo or brand colours (OQ 40), or Lighthouse on the live site shows that CSS or fonts hurt the 80 target.

## 2026-12-25 — HTTPS redirect and HSTS stay off until Render's proxy behaviour is verified (ASSUMPTION)
Why: `manage.py check --deploy` reports only two warnings, W008 (`SECURE_SSL_REDIRECT`) and W004 (`SECURE_HSTS_SECONDS`). Both depend on Django knowing that the request came over HTTPS. Behind Render's TLS proxy that is not verified (OQ 39). If it is wrong, a redirect would loop forever and HSTS cannot be undone for browsers that saw it. Session and CSRF cookies are already `Secure` when DEBUG is off, and `DJANGO_CSRF_TRUSTED_ORIGINS` lets the HTTPS admin login pass the CSRF origin check.
Rejected: turning the redirect on now (risk of a redirect loop on the live site); `SECURE_PROXY_SSL_HEADER` now (it trusts a header that has not been checked).
Revisit when: after the first deploy, once the real request headers on Render are known (then set the header, the redirect and a small HSTS value, and re-run `check --deploy`).

## 2026-12-25 — Deploy tooling: gunicorn, WhiteNoise, an errexit `build.sh`, Python 3.13
Why: Django's own `runserver` is for development only, so production runs `gunicorn config.wsgi:application` (Render's Django guide uses the same pattern). Static files are served by WhiteNoise from the same process, so no extra static host is needed; `CompressedStaticFilesStorage` (not the hashed Manifest variant) so tests and local runs work without `collectstatic`. `build.sh` uses `set -o errexit`: a failed migration stops the deploy and the old version keeps running. It also runs `setup_roles`, and optionally creates the first admin and the demo data from environment variables. `PYTHON_VERSION=3.13` because the tests ran on 3.13; Render's default is a newer version that was not tested here. Checked locally: the script ran twice without errors, gunicorn served `/health` (200), the admin CSS (200) and refused an unknown host (400), and all 12 tests pass.
Rejected: serving static files from a second service (more to set up); an interactive `createsuperuser` (the Free plan's shell access was not verified); no Python pin (Render's default may change under us).
Revisit when: the first deploy on Render shows something different from these local checks.

## 2026-12-23 — Maintain ai-log/raw/ by hand again (developer override, supersedes the 21:55 "stop" entry)
Why: developer's instruction at 23:01: keep `raw/` by hand and add today's prompts. `/hooks` is not available in the cloud session, so the hook still cannot be confirmed to run there. The missing prompts from 21:55 to 23:01 were added with the same "restored" label.
Rejected: waiting for the local hook only (it covers just the prompts typed in the local Claude Code, and the gap would stay).
Revisit when: the local hook is confirmed to write `raw/` files; after that, entries typed in the cloud chat are the only ones that need manual copies.

## 2026-12-23 — Login attempt limiting with django-axes 9.1.1: 5 failures per IP, 15 minutes cool-off (PROPOSED, waiting for the developer's confirmation)
Why: OQ 31 asked for a library chosen from official sources. django-axes is a Jazzband project whose own description is to track suspicious login attempts and block brute-force attacks; its docs (read 2026-12-23) say version 9 needs Python 3.11+ and Django 5.2+, which is exactly our stack. It works with the Django admin login through an authentication backend and a middleware, stores attempts in the database by default, and needs no extra service. Settings chosen by me: `AXES_FAILURE_LIMIT = 5`, `AXES_COOLOFF_TIME` = 15 minutes, lock by IP, a successful login resets the counter. A test proves it: after 5 wrong passwords even the correct password gets HTTP 429.
Rejected: django-ratelimit-backend (its documentation lists releases only up to 2017, and it needs a replacement admin site, so I did not trust it for Django 5.2); writing our own counter (more code and more room for mistakes for a login form). django-ratelimit (decorator style) was not checked in detail; it stays a candidate for the public JSON endpoints (rate limiting there is a separate task).
Revisit when: the client IP seen behind Render's proxy is wrong (OQ 39), when office colleagues lock each other out, or when the numbers (5 / 15 minutes) need changing.

## 2026-12-23 — Zones: content admin only views, head admin creates and decides who links a new store (CONFIRMED)
Why: developer's answer to OQ 38 (2026-12-23 21:45). This matches what `setup_roles` already does (content admin has view-only on zones; head admin has full rights). PRD F6 keeps its wording ("link to a floor and map zone"); the head admin decides how a new store gets its zone.
Rejected: giving the content admin the right to create or change zones (would let polygons be edited by the people who only manage store text).
Revisit when: the stakeholder answers OQ 35 (who holds which role) or the head admin becomes a bottleneck.

## 2026-12-23 — Stop maintaining ai-log/raw/ by hand (developer override, supersedes the manual restoration for new prompts)
Why: developer's instruction at 21:45: do not touch `ai-log/raw/` for now, because they are installing Claude Code on their own computer, where the prompt hook can run. Raw entries restored by hand end at 21:27 on 2026-12-23; prompts after that are only in `ai-log/sessions/` (the journal is still kept).
Rejected: continuing manual copies (the developer said stop).
Revisit when: the hook runs locally; then check that `ai-log/raw/` gets files automatically and note the gap in the submission.

## 2026-12-23 — Admin roles as Django groups created by `setup_roles`; head admin cannot create superusers (ASSUMPTION)
Why: PRD F6 confirmed two roles. Groups "Bosh admin" (users, floors, zones, categories) and "Kontent admin" (stores, promotions) are filled by an idempotent command `python manage.py setup_roles`, so the same permissions can be recreated on any database (also at deploy). Extra read-only permissions are an assumption: head admin can view stores and promotions; content admin can view floors, zones and categories (needed to pick a category). A head admin who may edit users could otherwise promote himself, so the user admin hides `is_superuser` and raw permissions and hides superusers from non-superusers (5 tests in `catalog/tests.py`). The question of who creates a zone for a new store is open: OQ 38.
Rejected: roles created in a data migration (permissions do not exist yet at that point); giving the head admin full superuser rights (too wide).
Revisit when: the stakeholder answers OQ 35 or OQ 38.

## 2026-12-23 — Demo data by `seed_demo`: 3 floors, 30 stores, 8 categories, generic names (ASSUMPTION)
Why: the real counts are unknown (OQ 1–2), so the numbers are invented and everything is `is_demo=True`. Names are generic ("Namuna Kiyim A1") so no real brand is used. The command deletes only demo rows and recreates them, so running it twice is safe and real data stays (tests check this). Zones are rectangles in a 1000×500 SVG space; three stores have two zones (one of them on another floor) to exercise the rule.
Rejected: realistic shop names (could match real businesses); a JSON fixture (cannot delete old demo rows by itself).
Revisit when: real plans or store lists arrive (OQ 1, 2, 28), or nicer names are wanted for screenshots.

## 2026-12-23 — Model details beyond the docs: delete rules, optional start date, Uzbek locale (CONFIRMED)
Why: ARCHITECTURE.md did not say what happens on delete. Floor→Zone is PROTECT so deleting a floor by mistake cannot silently remove its zones (checked: ProtectedError). Zone→Store and Promotion→Store are CASCADE because a zone or promotion without a store has no meaning (OQ 29). `Promotion.starts_at` is optional because PRD F8 only requires an end date; a database constraint keeps `ends_at` >= `starts_at` when both are set (checked: rejected). `LANGUAGE_CODE = "uz"` and `TIME_ZONE = "Asia/Tashkent"` so the admin and dates match the users.
Rejected: CASCADE on floors (silent data loss); required `starts_at` (extra work for admins); English admin.
Revisit when: the stakeholder answers OQ 29, or admins ask for different delete behaviour.
Status: confirmed by the developer on 2026-12-23 21:27 (PROTECT on floors, CASCADE on stores, optional `starts_at`, `uz`, `Asia/Tashkent`).

## 2026-12-23 — Settings from environment variables; local SQLite when DATABASE_URL is empty
Why: secrets must never be in code (AGENTS.md section 7). `DJANGO_SECRET_KEY` has no default at all, not even in DEBUG (developer's rule, 2026-12-23 21:27): the app refuses to start without it, so local work needs a `.env` with a generated key. `DJANGO_DEBUG` is off unless switched on. `DATABASE_URL` set → PostgreSQL (Neon); empty → local SQLite, so work does not wait for a Neon account. Libraries: `dj-database-url`, `python-dotenv`, `psycopg`.
Rejected: a secret key in settings.py (leaks into git history); PostgreSQL only (needs the account first).
Revisit when: tests or queries behave differently on SQLite and PostgreSQL; then run tests on PostgreSQL too before every deploy.

## 2026-12-23 — Django 5.2 LTS (not 6.1)
Why: 5.2 is a long-term support release with security fixes until April 2028 (djangoproject.com/download, read 2026-12-23). 6.1 is newer but not LTS. Installed 5.2.20 on Python 3.13 without errors.
Rejected: Django 6.1 (shorter support, fewer matching tutorials and libraries).
Revisit when: a library we need requires 6.x, or the project outlives 2028.

## 2026-12-23 — Restore ai-log/raw/ by hand from the session journals (override of "never edit raw/")
Why: the UserPromptSubmit hook (`scripts/log_prompt.py`) did not run in the cloud session, so `ai-log/raw/` stayed empty since 17 Dec. The script works by hand and the hook config is correct, so the cause is the runtime, not the repo (the exact cause is not proven). SUBMISSION.md asks for all prompts in `raw/`. Developer approved on 2026-12-23 16:33 ("ha").
Rejected: leaving `raw/` empty (fails the submission checklist); fixing the hook locally (the repo is not cloned on the developer's computer, and setup time is short before the 26 Dec deadline).
Revisit when: the repo is run in a local Claude Code where hooks fire. Then new prompts go to `raw/` automatically; the restored files stay and keep their "restored" note.

## 2026-12-23 — Four stages (0.1.0–0.4.0) in three work sessions; submission on 26 December
Why: developer confirmed variant C and his availability: 23 Dec 5 h, 25 and 26 Dec 8–9 h each, no work on 24 or 27 Dec. The official deadline is 27 Dec, so submission is on 26 Dec (about 21–23 hours in total). A tagged working version after every stage keeps a fallback if time runs out. The hour estimate per stage is mine and unmeasured.
Rejected: 3 stages with the map last (the riskiest part would have no time for fixes); map first without a catalog (stage too large, few stores to show).
Revisit when: the 25 Dec evening checkpoint shows the plan is behind; then the cut order F9, F4b, F5b applies and any Must cut needs developer approval.

## 2026-12-23 — Backup: rebuild demo data from a script, plus a manual export before submission
Why: all data is demo (F11), so rebuilding takes minutes and costs $0. The developer confirmed it together with the security checklist. Neon's own restore features were not checked (OQ 33).
Rejected: relying on Neon restore (free-tier availability and window unverified); scheduled automatic dumps (not needed for demo data).
Revisit when: real data appears; then an automatic backup is required.

## 2026-12-23 — Hosting: Render Free web service
Why: the only free option in RESEARCH.md that runs a Python server and has readable terms: 750 free hours per month, sleeps after 15 minutes with about 1 minute wake-up, rollback only to the last 2 deploys. Cost $0.
Rejected: Railway (its own docs say $1 and $5 free credit; Hobby $5/month would use the whole budget); Vercel Hobby (non-commercial, OQ 22) and Netlify (terms unread, OQ 23, Django fit unchecked); Cloudflare Pages (static only, the admin would be impossible).
Revisit when: Render's card requirement or terms block the deploy (OQ 32), or a free host that does not sleep is found.

## 2026-12-23 — Store photos are stored in the database
Why: free hosts erase the file system on restart, so uploaded files would vanish (OQ 27). F5 needs one photo per store: 100 stores at 300 KB is about 30 MB, about 3% of Neon's 1 GB (my assumptions, the store count is unknown, OQ 1).
Rejected: an external storage service (free limits and card requirement unchecked; a card would clash with the $5 rule); photos as static files in the repo (admin upload F6 would not work).
Revisit when: the number of stores or photos grows into the thousands, or the 1 GB limit comes close.

## 2026-12-23 — The floor map is plain SVG, not Leaflet or ExpoFP
Why: the Must part of F4 needs only floor selection, clickable zones, highlight and a popup; zoom and pan is Should (F4b) and the first to be cut. The TZ also describes SVG polygons per floor. Zone shapes are stored as JSON, so the data still works with Leaflet later.
Rejected: Leaflet CRS.Simple (new library, phone behaviour untested, OQ 25); ExpoFP (free limit 100 POI, ad footer, terms unread, OQ 19).
Revisit when: the phone prototype shows small zones cannot be tapped, or F4b becomes necessary.

## 2026-12-23 — Two admin roles: head admin and content admin
Why: 10 admins are expected; least privilege is cheap with Django groups. The head admin manages admins, floors, zones and categories; the content admin manages stores and promotions. Login with username and password, no registration, failed attempts are limited (F6).
Rejected: all admins equal (any admin could delete anything); per-store ownership (that is the tenant cabinet, Could).
Revisit when: store owners get their own cabinet in the second stage. Who holds which role is open (OQ 35).

## 2026-12-23 — Small read-only JSON endpoints; writes stay in Django admin
Why: search and the map need data without page reloads, while all writing stays behind the admin's built-in protection. A full REST API is not needed for the MVP (the Telegram bot is Could).
Rejected: no API at all (search would reload the page; the TZ asks for an API); full REST API (extra library and auth work in 4 days).
Revisit when: the Telegram bot or a mobile client is built.

## 2026-12-23 — Data model: store–category many-to-many, store–zones one-to-many
Why: the developer's rules: a store can belong to several categories; a zone belongs to one store; a store can have several zones, even on different floors. Both are architecture assumptions for flexibility, not client requirements. Django creates the join table automatically.
Rejected: one category per store (a shoe-and-clothes store would be missed by a filter); free-text tags (typos break filtering).
Revisit when: the client's real store data has a different shape (OQ 1–2), or the empty-zone rule changes (OQ 29).

## 2026-12-23 — Django monolith with PostgreSQL on Neon
Why: Django brings an admin, login and CSRF protection, which covers most of F6 (RESEARCH 4.3, 4.8); one project and one language the developer already uses (Python, SQL); a 4-day deadline. Neon Free: 1 GB, no card, no 30-day expiry (Render's free Postgres expires after 30 days, Supabase pauses after a week).
Rejected: Django API + React/Next.js (two projects, two deploys); Next.js full stack (the admin must be written, Vercel Hobby is non-commercial, OQ 22).
Revisit when: the second stage needs a separate frontend or a mobile client.

## 2026-12-23 — Expected load: 10 admins and 10 000 visitors
Why: the developer cannot state concurrency; my reading is 10 000 anonymous visitors per day. With my assumptions (5 pages per visit, 10% in the peak hour, 3-minute visits) that is about 50 concurrent visitors (an assumption, not a measurement). The load is read-heavy, so the catalog can be cached.
Rejected: designing for thousands of concurrent users (no source supports it).
Revisit when: real traffic is measured, or the developer says 10 000 means concurrent users (OQ 37).

## 2026-12-20 — PRD updated to 0.2 with the approved MoSCoW split (P1–P8)
Why: developer approved the T5 evaluation and asked to put it into the PRD (2026-12-20 19:06); F3, F4, F5 were split into Must and Could/Should parts, F10 and F6 were made concrete, empty/loading/error states were added as a Must quality requirement, and events were set to Won't (OQ 24).
Rejected: keeping map zoom inside Must (not tested on a phone, RESEARCH 4.1); adding a gallery to Must (no evidence).
Revisit when: the map prototype (OQ 25) or the client's answer on events (OQ 24) changes priorities. Supplements the entry "MoSCoW classification of F1–F11 approved as a research proposal".

## 2026-12-20 — MoSCoW classification of F1–F11 approved as a research proposal (PRD not changed yet)
Why: developer confirmed the T5 evaluation (RESEARCH.md section 5) at 19:02 and asked not to touch the PRD yet; proposals P1–P8 wait for a separate go-ahead.
Rejected: editing the PRD immediately (developer said not yet); dropping admin image upload from Must (stays Must with one image, type and size limits).
Revisit when: map prototype (OQ 25), hosting terms (OQ 22, 23, 27) or the client's answers (OQ 24) change effort or priority.

## 2026-12-20 — MallSini is dropped from the competitor analysis
Why: The developer decided so after the official site could not be read (fetch was declined). The 5 sites analysed are the ones the developer supplied (Tashkent City Mall, Dostyk Plaza, Dubai Mall, Mall of the Emirates, Mall of Istanbul), so the "at least 5 similar projects" goal in guide/02-research.md is still met.
Rejected: Substituting another site for MallSini (would invent a competitor the developer did not choose); using the vendor showcase text as a source (single secondary source, level C).
Revisit when: the developer wants MallSini back and allows reading mallsini.com.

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
