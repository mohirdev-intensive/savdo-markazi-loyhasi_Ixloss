## Now
Phase 4 (build), end of 2026-12-25. Stage 1 (0.1.0) is deployed; the release files are committed and pushed, but `v0.1.0` is not tagged because the live admin login still fails (login or password not accepted). Stage 2 (0.2.0) has only its home page; the store list, search and store card are not started, and Stage 3 (map) is untouched.
Next step: check the Render build log for the `Superuser` line (or create a new admin username through the environment variables), then tag v0.1.0; at the checkpoint decide what to cut (order F9, F4b, F5b), then Stage 2.

## Open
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
