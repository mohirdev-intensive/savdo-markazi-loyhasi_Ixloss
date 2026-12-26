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

## 2026-12-26 — Floor map with clickable zones (0.3.0)
Source: developer, 2026-12-23 (Stage 3 of docs/STAGES.md; F4b zoom was cut on 2026-12-26)

### Added
- Floor map page `/map/` with a floor selector, clickable store zones and the chosen store marked by colour, outline and a dot
- Popup under the map when a zone is clicked; without JavaScript each zone is a plain link to the store card
- List of the floor's stores under the map, as a fallback for small zones on phones
- "Show on map" button on the store card and a Map link in the menu and footer
- Three invented demo floor plans in `static/plans/`, set by `seed_demo`
- Zone shape check in the admin (at least 3 points inside the 1000 x 500 plan)

### Fixed
- SVG numbers are prepared in Python, because the Uzbek locale printed 255,5 and the marker was not drawn

## 2026-12-26 — Store catalogue, search, store card and photos (0.2.0)
Source: developer, 2026-12-23 (Stage 2 of docs/STAGES.md; F9, F4b, F5b cut on 2026-12-26)

### Added
- Store list `/stores/` with category filter and search that treats every apostrophe variant of o' and g' as equal
- Store card `/stores/<slug>/` with floors from zones, opening hours, `tel:` and Telegram links, and current promotions
- Photo upload in the admin (JPEG, PNG, WebP, up to 500 KB, checked by file header) and serving from the database
- Read-only JSON `GET /api/stores/` and a per-IP request limit (429) on public pages
- All visible texts in `catalog/texts.py`, a demo banner, and site 404 and 429 pages
- Phone and Telegram link checks in the admin form

### Changed
- Home page: search box, category cards and promotion cards link to the catalogue and store cards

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

