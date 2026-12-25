## Now
Phase 4 (build), Stage 1 (0.1.0): the deploy files are written and checked locally (gunicorn, WhiteNoise, `build.sh` run twice, 12 tests pass); first version of `docs/DEPLOY.md` is written; nothing is committed since the login-limit commits and nothing is deployed.
Next step: developer creates the Neon and Render accounts (stop if a card is asked) and confirms django-axes (OQ 31); then the first deploy.

## Open
- [ ] Developer confirms the login-limit choice: django-axes, 5 failures, 15 minutes (OQ 31)
- [ ] Create Neon and Render accounts; check Render's card requirement before anything is entered (OQ 32)
- [ ] Stage 1: first deploy to Render Free with Neon; check `/health`, fix `docs/DEPLOY.md` where reality differs
- [ ] Stage 1: tests for models, rules, `/health` and role permissions
- [ ] Send the /cost or /usage figure so ai-log/COSTS.md can be filled (tokens and price are still Unknown)
- [ ] Answer or schedule OQ 1, 2, 28–39 (floor and store counts, plan file, empty-zone rule, opening hours format, roles, load meaning)
- [ ] Commit the uncommitted docs when the developer asks; the developer earlier said to push after planning

## Phases
- [ ] 4. Build: stage by stage, VERSION + CHANGELOG + git tag per stage
- [ ] 5. Ship: live URL, docs/DEPLOY.md with rollback steps
- [ ] 6. Reflect: PORTFOLIO.md, ai-log/PROGRESS.md

## Done
- [x] Stage 1, task 8 (first part): deploy files (`build.sh`, gunicorn, WhiteNoise) and first `docs/DEPLOY.md` with rollback (0.1.0, in progress)
- [x] Stage 1, tasks 5–6: login attempt limiting (django-axes) and `GET /health`; 12 tests (0.1.0, in progress)
- [x] Stage 1, tasks 3–4: admin with two roles and `is_demo` column; demo seed command; 8 tests (0.1.0, in progress)
- [x] Stage 1, tasks 1–2: Django project with environment-based settings; models and migration (0.1.0, in progress)
- [x] Phase 3 Planning: PRD 0.3, ARCHITECTURE.md, STAGES.md, decisions, README; developer moved on to the build on 2026-12-23 (0.0.0)
- [x] Phase 1 Brainstorm: docs/brainstorm/, OPEN_QUESTIONS.md, PRD v0.1, commit 2d9c412 (0.0.0)
- [x] Phase 2 Research: RESEARCH.md T1–T5 and sections 6–8, PRD 0.2 (0.0.0)
- [x] Choose a project: projects/mall-portal (0.0.0)
- [x] Fork the template (0.0.0)
