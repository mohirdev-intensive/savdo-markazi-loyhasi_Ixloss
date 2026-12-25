# Changelog

Notable changes to this project. Newest first. Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), versions: [SemVer](https://semver.org/).

<!--
Every release (end of a stage) gets one entry. The version in parentheses equals the VERSION file.

## YYYY-MM-DD — Short description (X.Y.Z)
Source: <who asked>, <date> (<their words or the reason>)

### Added
- One item per bullet; the first line stands alone.
### Changed
### Fixed
### Removed

Then: git tag -a vX.Y.Z -m "Short description" && git push --tags
-->

## 2026-12-25 — Foundation, admin, deploy and a first public page (0.1.0)
Source: developer, 2026-12-23 (Stage 1 of docs/STAGES.md, confirmed with the planning decisions)

### Added
- Django project with settings from environment variables: SQLite locally, PostgreSQL (Neon) when `DATABASE_URL` is set
- Models for floors, categories, stores (many-to-many with categories), zones and promotions
- Admin with two roles (head admin, content admin) created by `setup_roles`, and an `is_demo` column
- `seed_demo` command: 3 floors, 8 categories, 30 stores, 33 zones, 6 promotions, all marked as demo
- Login attempt limiting with django-axes: 5 failures per IP, 15 minutes cool-off
- `GET /health` returning the status and the version
- Public home page with plain mobile-first CSS: hero, categories, current promotions, facts strip
- Deploy files: gunicorn, WhiteNoise, `build.sh`, and `docs/DEPLOY.md` with rollback and troubleshooting
- 24 tests for roles, demo data, login limit, `/health`, the home page and the data rules

### Fixed
- `/health` answered 400 to Render's health check, which calls the instance by its private IP
- `build.sh` hid an incomplete admin setup; it now names the missing variables and can clear login lockouts

