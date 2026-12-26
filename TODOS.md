## Now
Phase 4 (build), 2026-12-26. VERSION is 0.4.0 (Stage 4 and the redesign). Tag v0.3.0 exists locally in the cloud copy only (the push of tags failed); v0.4.0 is not created yet.
Next step: developer fixes the live admin login, syncs the local clone, writes PORTFOLIO.md, sends /cost, tests on a phone; then tag v0.4.0, SUBMISSION.md checklist and the form.

## Open
- [ ] Independent review (fresh session or other tool) of auth and public endpoints before submission (AGENTS.md section 7)
- [ ] Developer: measure the Render wake-up time, run the manual database export, test the map on a real phone
- [ ] Developer: write PORTFOLIO.md in own words; send /cost or /usage for COSTS.md
- [ ] Developer confirms the login-limit choice: django-axes, 5 failures, 15 minutes (OQ 31)
- [ ] Check Neon's restore window in its official docs (the developer reported 6 hours) and measure the wake-up time (OQ 33)
- [ ] Stage 1: verify the live site (admin login, demo stores in the admin), remove `DJANGO_SUPERUSER_*` from Render, fix `docs/DEPLOY.md` where reality differs (domain has no `_`, Neon direct string)
- [ ] Send the /cost or /usage figure so ai-log/COSTS.md can be filled (tokens and price are still Unknown)
- [ ] Answer or schedule OQ 1, 2, 28–40 (floor and store counts, plan file, empty-zone rule, opening hours format, roles, load meaning)

## Phases
- [ ] 4. Build: stage by stage, VERSION + CHANGELOG + git tag per stage
- [ ] 5. Ship: live URL, docs/DEPLOY.md with rollback steps
- [ ] 6. Reflect: PORTFOLIO.md, ai-log/PROGRESS.md

## Done
- [x] Stage 4: promotions page with "Tez orada", premium mall redesign, demo logos and hero banner, photo request limit, security probe (own), backup steps; 106 tests (0.4.0)
- [x] Stage 3: floor map `/map/`, popup, store list fallback, demo plans, zone shape checks; 85 tests (0.3.0)
- [x] Stage 2: store catalogue, search with apostrophe variants, store card, photo upload, JSON endpoint, request limit, site texts, demo banner (0.2.0)
- [x] Stage 1: tests for the data rules (many-to-many, PROTECT, CASCADE, promotion dates); 24 tests, docs and README updated for the release (0.1.0, release pending)
- [x] Stage 1: `build.sh` reports an incomplete admin setup and can clear login lockouts (0.1.0, in progress)
- [x] Stage 2, task 1: base template, plain CSS (palette from the developer), home page `/`; 17 tests (0.2.0, in progress)
- [x] Stage 1, task 8 (second part): first deploy to Render; `/health` fix for the private-IP health check (0.1.0, in progress; database not yet verified live)
- [x] Stage 1, task 8 (first part): deploy files (`build.sh`, gunicorn, WhiteNoise) and first `docs/DEPLOY.md` with rollback (0.1.0, in progress)
- [x] Stage 1, tasks 5–6: login attempt limiting (django-axes) and `GET /health`; 12 tests (0.1.0, in progress)
- [x] Stage 1, tasks 3–4: admin with two roles and `is_demo` column; demo seed command; 8 tests (0.1.0, in progress)
- [x] Stage 1, tasks 1–2: Django project with environment-based settings; models and migration (0.1.0, in progress)
- [x] Phase 3 Planning: PRD 0.3, ARCHITECTURE.md, STAGES.md, decisions, README; developer moved on to the build on 2026-12-23 (0.0.0)
- [x] Phase 1 Brainstorm: docs/brainstorm/, OPEN_QUESTIONS.md, PRD v0.1, commit 2d9c412 (0.0.0)
- [x] Phase 2 Research: RESEARCH.md T1–T5 and sections 6–8, PRD 0.2 (0.0.0)
- [x] Choose a project: projects/mall-portal (0.0.0)
- [x] Fork the template (0.0.0)
