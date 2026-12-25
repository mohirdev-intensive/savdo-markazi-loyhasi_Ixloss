from datetime import timedelta

from django.contrib.auth.models import Group, User
from django.core.management import call_command
from django.conf import settings
from django.test import TestCase
from django.utils import timezone
from django.utils.html import escape
from django.db import IntegrityError, transaction
from django.db.models import ProtectedError

from .models import Category, Floor, Promotion, Store, Zone
from .roles import CONTENT_ADMIN, HEAD_ADMIN


class RolePermissionTests(TestCase):
    """Protects the two-role rule (PRD F6): who may manage what."""

    @classmethod
    def setUpTestData(cls):
        call_command("setup_roles", verbosity=0)
        cls.head = User.objects.create_user("head", password="x", is_staff=True)
        cls.head.groups.add(Group.objects.get(name=HEAD_ADMIN))
        cls.content = User.objects.create_user("content", password="x", is_staff=True)
        cls.content.groups.add(Group.objects.get(name=CONTENT_ADMIN))
        cls.boss = User.objects.create_superuser("boss", password="x")

    def test_setup_roles_is_repeatable(self):
        call_command("setup_roles", verbosity=0)
        call_command("setup_roles", verbosity=0)
        self.assertEqual(Group.objects.count(), 2)

    def test_content_admin_manages_stores_and_promotions_only(self):
        for model in ("store", "promotion"):
            for action in ("view", "add", "change", "delete"):
                self.assertTrue(self.content.has_perm(f"catalog.{action}_{model}"))
        for perm in ("catalog.add_zone", "catalog.change_floor",
                     "catalog.add_category", "auth.add_user", "auth.change_user"):
            self.assertFalse(self.content.has_perm(perm), perm)

    def test_head_admin_manages_users_floors_zones_categories_not_stores(self):
        for perm in ("auth.add_user", "auth.change_user", "catalog.add_floor",
                     "catalog.change_zone", "catalog.delete_category"):
            self.assertTrue(self.head.has_perm(perm), perm)
        self.assertTrue(self.head.has_perm("catalog.view_store"))
        for perm in ("catalog.add_store", "catalog.change_store", "catalog.add_promotion"):
            self.assertFalse(self.head.has_perm(perm), perm)

    def test_admin_pages_follow_the_roles(self):
        self.client.force_login(self.content)
        self.assertEqual(self.client.get("/admin/catalog/store/").status_code, 200)
        self.assertEqual(self.client.get("/admin/auth/user/").status_code, 403)
        self.client.force_login(self.head)
        self.assertEqual(self.client.get("/admin/auth/user/").status_code, 200)
        self.assertEqual(self.client.get("/admin/catalog/store/add/").status_code, 403)

    def test_head_admin_cannot_make_superusers_or_touch_them(self):
        self.client.force_login(self.head)
        page = self.client.get(f"/admin/auth/user/{self.content.pk}/change/")
        self.assertEqual(page.status_code, 200)
        fields = page.context["adminform"].form.fields
        self.assertNotIn("is_superuser", fields)
        self.assertNotIn("user_permissions", fields)
        # a superuser is not reachable at all
        self.assertEqual(
            self.client.get(f"/admin/auth/user/{self.boss.pk}/change/").status_code, 302
        )


class SeedDemoTests(TestCase):
    """Protects F11: demo data is always marked and never mixes with real data."""

    def test_seed_creates_marked_demo_data(self):
        call_command("seed_demo", verbosity=0)
        self.assertEqual(Floor.objects.count(), 3)
        self.assertEqual(Store.objects.count(), 30)
        self.assertEqual(Category.objects.count(), 8)
        self.assertTrue(Zone.objects.count() >= 30)
        for model in (Floor, Category, Store, Zone, Promotion):
            self.assertFalse(model.objects.filter(is_demo=False).exists(), model)

    def test_seed_is_repeatable_and_keeps_real_data(self):
        real_floor = Floor.objects.create(name="Real floor", is_demo=False)
        real_store = Store.objects.create(name="Real store", slug="real", is_demo=False)
        call_command("seed_demo", verbosity=0)
        call_command("seed_demo", verbosity=0)
        self.assertEqual(Store.objects.filter(is_demo=True).count(), 30)
        self.assertTrue(Floor.objects.filter(pk=real_floor.pk).exists())
        self.assertTrue(Store.objects.filter(pk=real_store.pk).exists())

    def test_store_with_several_zones_and_several_categories(self):
        call_command("seed_demo", verbosity=0)
        multi_floor = [s for s in Store.objects.all() if s.zones.values("floor").distinct().count() > 1]
        self.assertTrue(multi_floor, "some store should have zones on different floors")
        self.assertTrue(any(s.categories.count() > 1 for s in Store.objects.all()))
        for zone in Zone.objects.all():
            self.assertEqual(len(zone.shape), 4)


class LoginLimitTests(TestCase):
    """Protects the login attempt limit (OQ 31): django-axes, 5 failures."""

    def setUp(self):
        self.user = User.objects.create_user("admin1", password="right-pass", is_staff=True)

    def wrong_login(self):
        return self.client.post("/admin/login/", {"username": "admin1", "password": "bad"})

    def test_few_failures_do_not_lock_out(self):
        for _ in range(2):
            self.assertEqual(self.wrong_login().status_code, 200)  # form shown again
        ok = self.client.post("/admin/login/", {"username": "admin1", "password": "right-pass"})
        self.assertEqual(ok.status_code, 302)  # logged in, redirected to the admin

    def test_lockout_after_limit_even_with_correct_password(self):
        for _ in range(settings.AXES_FAILURE_LIMIT):
            self.wrong_login()
        locked = self.client.post("/admin/login/", {"username": "admin1", "password": "right-pass"})
        self.assertEqual(locked.status_code, 429)


class HealthTests(TestCase):
    """Protects GET /health: 200 and the version from the VERSION file."""

    def test_health_returns_ok_and_version(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        expected = (settings.BASE_DIR / "VERSION").read_text(encoding="utf-8").strip()
        self.assertEqual(response.json(), {"status": "ok", "version": expected})

    def test_health_accepts_only_get(self):
        self.assertEqual(self.client.post("/health").status_code, 405)

    def test_health_works_with_private_ip_host(self):
        # Render's health checker uses the instance's private IP as Host.
        response = self.client.get("/health", HTTP_HOST="10.216.27.51:10000")
        self.assertEqual(response.status_code, 200)

    def test_other_paths_still_reject_unknown_host(self):
        response = self.client.get("/admin/login/", HTTP_HOST="10.216.27.51:10000")
        self.assertEqual(response.status_code, 400)


class HomePageTests(TestCase):
    """Protects the public home page: it works empty, lists categories, hides non-current promotions."""

    def test_empty_database_still_renders(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Hozircha kategoriyalar qo'shilmagan")
        self.assertContains(response, "Hozircha faol aksiyalar yo'q")

    def test_lists_categories_and_current_promotions(self):
        call_command("seed_demo", verbosity=0)
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        for category in Category.objects.all():
            self.assertContains(response, escape(category.name))
        self.assertContains(response, "gacha")  # at least one current promotion is shown

    def test_expired_and_future_promotions_are_hidden(self):
        call_command("seed_demo", verbosity=0)
        Promotion.objects.all().delete()
        store = Store.objects.first()
        today = timezone.localdate()
        Promotion.objects.create(store=store, title="Eski aksiya", ends_at=today - timedelta(days=1))
        Promotion.objects.create(
            store=store, title="Kelasi aksiya",
            starts_at=today + timedelta(days=2), ends_at=today + timedelta(days=5),
        )
        Promotion.objects.create(store=store, title="Joriy aksiya", ends_at=today)
        response = self.client.get("/")
        self.assertContains(response, "Joriy aksiya")
        self.assertNotContains(response, "Eski aksiya")
        self.assertNotContains(response, "Kelasi aksiya")


class ModelRuleTests(TestCase):
    """Protects the data rules confirmed in docs/decisions.md (2026-12-23)."""

    @classmethod
    def setUpTestData(cls):
        cls.floor1 = Floor.objects.create(name="1-qavat", sort_order=1)
        cls.floor2 = Floor.objects.create(name="2-qavat", sort_order=2)
        cls.store = Store.objects.create(name="Do'kon A", slug="dokon-a")

    def test_store_and_category_are_many_to_many(self):
        kiyim = Category.objects.create(name="Kiyim", slug="kiyim")
        sport = Category.objects.create(name="Sport", slug="sport")
        other = Store.objects.create(name="Do'kon B", slug="dokon-b")
        self.store.categories.set([kiyim, sport])
        other.categories.set([sport])
        self.assertEqual(set(self.store.categories.all()), {kiyim, sport})
        self.assertEqual(set(sport.stores.all()), {self.store, other})

    def test_store_may_have_zones_on_different_floors(self):
        Zone.objects.create(floor=self.floor1, store=self.store)
        Zone.objects.create(floor=self.floor2, store=self.store)
        self.assertEqual(self.store.zones.count(), 2)

    def test_zone_without_store_is_not_allowed(self):
        with self.assertRaises(IntegrityError), transaction.atomic():
            Zone.objects.create(floor=self.floor1, store=None)

    def test_floor_with_zones_cannot_be_deleted(self):
        Zone.objects.create(floor=self.floor1, store=self.store)
        with self.assertRaises(ProtectedError):
            self.floor1.delete()
        self.assertTrue(Floor.objects.filter(pk=self.floor1.pk).exists())

    def test_deleting_a_store_removes_its_zones_and_promotions(self):
        Zone.objects.create(floor=self.floor1, store=self.store)
        Promotion.objects.create(store=self.store, title="X", ends_at=timezone.localdate())
        self.store.delete()
        self.assertEqual(Zone.objects.count(), 0)
        self.assertEqual(Promotion.objects.count(), 0)

    def test_promotion_cannot_end_before_it_starts(self):
        today = timezone.localdate()
        with self.assertRaises(IntegrityError), transaction.atomic():
            Promotion.objects.create(
                store=self.store, title="Noto'g'ri",
                starts_at=today, ends_at=today - timedelta(days=1),
            )

    def test_promotion_start_date_is_optional(self):
        promo = Promotion.objects.create(
            store=self.store, title="Boshlanishsiz", ends_at=timezone.localdate(),
        )
        self.assertIsNone(promo.starts_at)
