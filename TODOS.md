## Now
Phase 4 (build), Stage 1 (0.1.0): Django project, settings from environment variables and the five models with migration are written and checked locally; nothing of this is committed yet.
Next step: admin with two roles, demo seed, login limiting, `/health`, then deploy (needs Neon and Render accounts).

## Open
- [ ] Create Neon and Render accounts; check Render's card requirement before anything is entered (OQ 32)
- [ ] Stage 1: admin with head admin and content admin groups; `is_demo` visible in admin
- [ ] Stage 1: demo seed command (3 floors, about 30 invented stores, zones; all marked demo)
- [ ] Stage 1: login attempt limiting; choose the library from official docs and log the choice (OQ 31)
- [ ] Stage 1: `GET /health` returning 200 and the version
- [ ] Stage 1: deploy to Render Free; first `docs/DEPLOY.md` with rollback
- [ ] Stage 1: tests for models, rules, `/health` and role permissions
- [ ] Send the /cost or /usage figure so ai-log/COSTS.md can be filled (tokens and price are still Unknown)
- [ ] Answer or schedule OQ 1, 2, 28–37 (floor and store counts, plan file, empty-zone rule, opening hours format, roles, load meaning)
- [ ] Commit the uncommitted docs when the developer asks; the developer earlier said to push after planning

## Phases
- [ ] 4. Build: stage by stage, VERSION + CHANGELOG + git tag per stage
- [ ] 5. Ship: live URL, docs/DEPLOY.md with rollback steps
- [ ] 6. Reflect: PORTFOLIO.md, ai-log/PROGRESS.md

## Done
- [x] Stage 1, tasks 1–2: Django project with environment-based settings; models and migration (0.1.0, in progress)
- [x] Phase 3 Planning: PRD 0.3, ARCHITECTURE.md, STAGES.md, decisions, README; developer moved on to the build on 2026-12-23 (0.0.0)
- [x] Phase 1 Brainstorm: docs/brainstorm/, OPEN_QUESTIONS.md, PRD v0.1, commit 2d9c412 (0.0.0)
- [x] Phase 2 Research: RESEARCH.md T1–T5 and sections 6–8, PRD 0.2 (0.0.0)
- [x] Choose a project: projects/mall-portal (0.0.0)
- [x] Fork the template (0.0.0)
