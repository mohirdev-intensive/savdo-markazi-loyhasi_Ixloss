# Lessons

One line per mistake that was corrected or gotcha that was found, plus the rule
that prevents it next time. Newest first.

<!--
- YYYY-MM-DD — <what happened> → Rule: <what we do from now on>
  e.g. 2026-12-20 — Deploy failed because .env was missing on the server → Rule: every new env var goes into .env.example in the same commit.
-->

- 2026-12-23 — `ai-log/raw/` stayed empty for a week because the prompt hook did not run in the cloud session, and nobody checked → Rule: after the first prompt of a session, check that `ai-log/raw/` got a file; if not, tell the developer at once.
- 2026-12-25 — No admin user existed on the live site: `build.sh` ran `createsuperuser --no-input` without `DJANGO_SUPERUSER_EMAIL` (Django refuses with "You must use --email with --noinput") and the `|| echo` after it hid the failure, so the first logins were rejected and the login limit locked the developer out → Rule: a step whose failure is swallowed must say clearly what is missing, and `docs/DEPLOY.md` must say that all three `DJANGO_SUPERUSER_*` values are required; after every deploy read the build log for "Superuser created successfully.".
