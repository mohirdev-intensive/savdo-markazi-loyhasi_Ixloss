"""The two admin roles as Django groups (PRD F6, ARCHITECTURE.md section 5).

Head admin   : manages admins (users), floors, zones and categories.
Content admin: manages stores and promotions.

Who holds which role is an open question (OQ 35). Extra permissions below
(read-only views) are ASSUMPTIONS, see docs/decisions.md.
Groups are created and refreshed by `python manage.py setup_roles`.
"""

HEAD_ADMIN = "Bosh admin"
CONTENT_ADMIN = "Kontent admin"

ALL = ("view", "add", "change", "delete")
VIEW = ("view",)

# "app_label.model" -> allowed actions
ROLE_PERMISSIONS = {
    HEAD_ADMIN: {
        "auth.user": ALL,
        "catalog.floor": ALL,
        "catalog.zone": ALL,
        "catalog.category": ALL,
        "catalog.store": VIEW,
        "catalog.promotion": VIEW,
    },
    CONTENT_ADMIN: {
        "catalog.store": ALL,
        "catalog.promotion": ALL,
        "catalog.category": VIEW,
        "catalog.floor": VIEW,
        "catalog.zone": VIEW,
    },
}
