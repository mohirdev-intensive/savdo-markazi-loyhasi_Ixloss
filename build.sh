#!/usr/bin/env bash
# Render build command: ./build.sh
# Stops at the first error, so a failed migration never goes live.
set -o errexit

pip install -r requirements.txt
python manage.py collectstatic --no-input
python manage.py migrate --no-input
python manage.py setup_roles

# Optional first admin. Set ALL THREE of DJANGO_SUPERUSER_USERNAME,
# DJANGO_SUPERUSER_EMAIL and DJANGO_SUPERUSER_PASSWORD in Render's environment,
# then remove them after the first login. Django refuses to create the user
# without the email, so a partial set is reported loudly instead of skipped.
if [ -n "${DJANGO_SUPERUSER_USERNAME:-}${DJANGO_SUPERUSER_EMAIL:-}${DJANGO_SUPERUSER_PASSWORD:-}" ]; then
  if [ -z "${DJANGO_SUPERUSER_USERNAME:-}" ] || [ -z "${DJANGO_SUPERUSER_EMAIL:-}" ] || [ -z "${DJANGO_SUPERUSER_PASSWORD:-}" ]; then
    echo "WARNING: admin NOT created. Set all three: DJANGO_SUPERUSER_USERNAME, DJANGO_SUPERUSER_EMAIL, DJANGO_SUPERUSER_PASSWORD."
  else
    python manage.py createsuperuser --no-input \
      || echo "NOTE: no user was created (see the message above; the user may already exist)."
  fi
else
  echo "No DJANGO_SUPERUSER_* variables set: no admin is created in this deploy."
fi

# Optional: clear the login lockouts (django-axes) during this deploy.
# Set RESET_LOGIN_LOCKS=1 for one deploy, then remove it (the limit stays on otherwise).
if [ "${RESET_LOGIN_LOCKS:-}" = "1" ]; then
  python manage.py axes_reset
fi

# Optional demo data: set SEED_DEMO=1 (only demo rows are replaced, real data stays).
if [ "${SEED_DEMO:-}" = "1" ]; then
  python manage.py seed_demo
fi
