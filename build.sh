#!/usr/bin/env bash
# Render build command: ./build.sh
# Stops at the first error, so a failed migration never goes live.
set -o errexit

pip install -r requirements.txt
python manage.py collectstatic --no-input
python manage.py migrate --no-input
python manage.py setup_roles

# Optional first admin: set DJANGO_SUPERUSER_USERNAME, DJANGO_SUPERUSER_EMAIL
# and DJANGO_SUPERUSER_PASSWORD in Render's environment, then remove them.
if [ -n "${DJANGO_SUPERUSER_USERNAME:-}" ] && [ -n "${DJANGO_SUPERUSER_PASSWORD:-}" ]; then
  python manage.py createsuperuser --no-input \
    || echo "createsuperuser skipped or failed (the user may already exist)."
fi

# Optional demo data: set SEED_DEMO=1 (only demo rows are replaced, real data stays).
if [ "${SEED_DEMO:-}" = "1" ]; then
  python manage.py seed_demo
fi
