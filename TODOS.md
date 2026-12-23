## Now
Phase 3 (planning): all decisions confirmed by the developer on 2026-12-23; PRD 0.3, ARCHITECTURE.md, STAGES.md, decisions.md and README written; nothing committed since 2d9c412.
Next step: developer reviews the Phase 3 documents, then Stage 1 (0.1.0): Django skeleton, models, admin with two roles, demo seed, deploy to Render + Neon. Schedule: 23 Dec 5 h, 25 and 26 Dec 8–9 h, submission on 26 Dec.

## Open
- [ ] Developer reviews ARCHITECTURE.md, STAGES.md and PRD 0.3 and confirms Phase 3 is finished
- [ ] Create Neon and Render accounts; check Render's card requirement before anything is entered (OQ 32)
- [ ] Stage 1 (0.1.0): Django project, `.env.example`, Neon connection from an environment variable
- [ ] Stage 1: models and migrations (floor, zone, store, category, promotion; many-to-many store–category)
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
- [ ] 3. Planning: detailed PRD, docs/ARCHITECTURE.md, docs/STAGES.md, docs/decisions.md, project README (written 2026-12-23; waiting for the developer's confirmation)
- [ ] 4. Build: stage by stage, VERSION + CHANGELOG + git tag per stage
- [ ] 5. Ship: live URL, docs/DEPLOY.md with rollback steps
- [ ] 6. Reflect: PORTFOLIO.md, ai-log/PROGRESS.md

## Done
- [x] Phase 1 Brainstorm: docs/brainstorm/, OPEN_QUESTIONS.md, PRD v0.1, commit 2d9c412 (0.0.0)
- [x] Phase 2 Research: RESEARCH.md T1–T5 and sections 6–8, PRD 0.2 (0.0.0)
- [x] Choose a project: projects/mall-portal (0.0.0)
- [x] Fork the template (0.0.0)
