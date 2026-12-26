from datetime import timedelta

from django.contrib.auth.models import Group, User
from django.core.management import call_command
from django.conf import settings
from django.core.cache import cache
from django.core.files.uploadedfile import SimpleUploadedFile
from django.template.loader import render_to_string
from django.test import TestCase as DjangoTestCase
from django.utils import timezone
from django.utils.html import escape
from django.db import IntegrityError, transaction
from django.db.models import ProtectedError

from .images import MAX_PHOTO_BYTES, sniff_image_type
from .models import Category, Floor, Promotion, Store, Zone
from .roles import CONTENT_ADMIN, HEAD_ADMIN
from .services import normalize, parse_shape, search_stores, zone_geometry
from .texts import TEXTS, get_text


class TestCase(DjangoTestCase):
    """Every test starts with an empty cache, so the request limit and the
    demo-banner flag never leak from one test into the next."""

    def _pre_setup(self):
        cache.clear()
        super()._pre_setup()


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
        self.assertContains(response, "Hozircha kategoriyalar qo&#x27;shilmagan")
        self.assertContains(response, "Hozircha faol aksiyalar yo&#x27;q")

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


PNG = b"\x89PNG\r\n\x1a\n" + b"\x00" * 40
JPEG = b"\xff\xd8\xff\xe0" + b"\x00" * 40
WEBP = b"RIFF\x00\x00\x00\x00WEBPVP8 " + b"\x00" * 20


def make_store(name, slug, *categories, **extra):
    store = Store.objects.create(name=name, slug=slug, **extra)
    store.categories.add(*categories)
    return store


class NormalizeTests(TestCase):
    """Protects F3: every way of typing o' and g' finds the same store."""

    def test_apostrophe_variants_are_equal(self):
        plain = normalize("Go'zallik O'yinchoq")
        for mark in ("\u02bb", "\u2018", "\u2019", "\u02bc", "`", "\u00b4", "\u2032"):
            self.assertEqual(normalize(f"Go{mark}zallik O{mark}yinchoq"), plain)

    def test_case_and_spaces_are_ignored(self):
        self.assertEqual(normalize("  KIYIM   do'kon "), "kiyim do'kon")

    def test_empty_and_none(self):
        self.assertEqual(normalize(""), "")
        self.assertEqual(normalize(None), "")


class SearchTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.beauty = Category.objects.create(name="Go'zallik", slug="gozallik")
        cls.shoes = Category.objects.create(name="Poyabzal", slug="poyabzal")
        cls.s1 = make_store("Lola salon", "lola-salon", cls.beauty)
        cls.s2 = make_store("Qadam", "qadam", cls.shoes)
        cls.s3 = make_store("Qadam va Lola", "qadam-va-lola", cls.shoes, cls.beauty)

    def names(self, *args, **kwargs):
        return sorted(s.name for s in search_stores(*args, **kwargs))

    def test_empty_query_returns_all(self):
        self.assertEqual(len(search_stores("")), 3)

    def test_search_by_store_name_ignoring_case(self):
        self.assertEqual(self.names("LOLA"), ["Lola salon", "Qadam va Lola"])

    def test_search_by_category_name_with_any_apostrophe(self):
        for query in ("go'zallik", "go\u02bbzallik", "go\u2019zallik"):
            self.assertEqual(self.names(query), ["Lola salon", "Qadam va Lola"], query)

    def test_every_word_must_match(self):
        self.assertEqual(self.names("qadam lola"), ["Qadam va Lola"])

    def test_category_filter_and_query_together(self):
        self.assertEqual(self.names("lola", category=self.shoes), ["Qadam va Lola"])

    def test_no_match(self):
        self.assertEqual(search_stores("zzz"), [])

    def test_sql_like_text_is_just_text(self):
        self.assertEqual(search_stores("'; DROP TABLE catalog_store; --"), [])
        self.assertEqual(Store.objects.count(), 3)


class StorePagesTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.beauty = Category.objects.create(name="Go'zallik", slug="gozallik")
        cls.shoes = Category.objects.create(name="Poyabzal", slug="poyabzal")
        cls.floor1 = Floor.objects.create(name="1-qavat", sort_order=1)
        cls.floor2 = Floor.objects.create(name="2-qavat", sort_order=2)
        cls.store = make_store(
            "Lola salon", "lola-salon", cls.beauty,
            description="Salon <b>tavsifi</b>", opening_hours="10:00-22:00",
            phone="+998 90 123 45 67", telegram_url="https://t.me/lola",
        )
        Zone.objects.create(floor=cls.floor1, store=cls.store, label="1-A1")
        Zone.objects.create(floor=cls.floor2, store=cls.store, label="2-B3")
        cls.other = make_store("Qadam", "qadam", cls.shoes)

    def test_list_shows_all_stores_and_categories(self):
        response = self.client.get("/stores/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Lola salon")
        self.assertContains(response, "Qadam")
        self.assertContains(response, "2 ta do&#x27;kon topildi")
        self.assertContains(response, "1-qavat, 2-qavat")
        self.assertContains(response, "Joylashuvi kiritilmagan")  # Qadam has no zone

    def test_list_search_with_modifier_apostrophe(self):
        response = self.client.get("/stores/", {"q": "go\u02bbzallik"})
        self.assertContains(response, "Lola salon")
        self.assertNotContains(response, ">Qadam</a></h2>")

    def test_list_category_filter(self):
        response = self.client.get("/stores/", {"category": "poyabzal"})
        self.assertContains(response, ">Qadam</a></h2>")
        self.assertNotContains(response, ">Lola salon</a></h2>")

    def test_unknown_category_slug_is_ignored(self):
        response = self.client.get("/stores/", {"category": "yoq-bunaqa"})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "2 ta do&#x27;kon topildi")

    def test_list_empty_result_message(self):
        response = self.client.get("/stores/", {"q": "zzz"})
        self.assertContains(response, "Hech narsa topilmadi")
        self.assertContains(response, "Filtrni tozalash")

    def test_search_text_is_escaped(self):
        response = self.client.get("/stores/", {"q": "<script>alert(1)</script>"})
        self.assertNotContains(response, "<script>alert(1)</script>")
        self.assertContains(response, "&lt;script&gt;")

    def test_long_query_is_cut(self):
        response = self.client.get("/stores/", {"q": "a" * 5000})
        self.assertEqual(response.status_code, 200)

    def test_detail_shows_facts_and_links(self):
        response = self.client.get("/stores/lola-salon/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "1-qavat, 1-A1")
        self.assertContains(response, "2-qavat, 2-B3")
        self.assertContains(response, "10:00-22:00")
        self.assertContains(response, 'href="tel:+998901234567"')
        self.assertContains(response, 'href="https://t.me/lola"')
        self.assertContains(response, "Salon &lt;b&gt;tavsifi&lt;/b&gt;")  # description is escaped
        self.assertNotContains(response, "/media/stores/")  # no photo uploaded

    def test_detail_without_optional_data(self):
        response = self.client.get("/stores/qadam/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Ma&#x27;lumot kiritilmagan")

    def test_detail_shows_only_current_promotions_of_this_store(self):
        today = timezone.localdate()
        Promotion.objects.create(store=self.store, title="Hozirgi aksiya", ends_at=today + timedelta(days=3))
        Promotion.objects.create(store=self.store, title="Eski aksiya", ends_at=today - timedelta(days=1))
        Promotion.objects.create(store=self.other, title="Boshqa do'kon aksiyasi", ends_at=today + timedelta(days=3))
        response = self.client.get("/stores/lola-salon/")
        self.assertContains(response, "Hozirgi aksiya")
        self.assertNotContains(response, "Eski aksiya")
        self.assertNotContains(response, "Boshqa do")

    def test_unknown_store_gives_the_site_404_page(self):
        response = self.client.get("/stores/yoq/")
        self.assertEqual(response.status_code, 404)
        self.assertContains(response, "Sahifa topilmadi", status_code=404)

    def test_pages_accept_get_only(self):
        for url in ("/stores/", "/stores/lola-salon/", "/api/stores/"):
            self.assertEqual(self.client.post(url).status_code, 405, url)

    def test_home_links_to_catalogue_and_store(self):
        Promotion.objects.create(store=self.store, title="Aksiya", ends_at=timezone.localdate())
        response = self.client.get("/")
        self.assertContains(response, "/stores/?category=gozallik")
        self.assertContains(response, "/stores/lola-salon/")
        self.assertContains(response, 'action="/stores/"')


class ApiTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.shoes = Category.objects.create(name="Poyabzal", slug="poyabzal")
        floor = Floor.objects.create(name="1-qavat", sort_order=1)
        store = make_store("Qadam", "qadam", cls.shoes)
        Zone.objects.create(floor=floor, store=store, label="1-A1")

    def test_returns_stores_as_json(self):
        response = self.client.get("/api/stores/", {"q": "qadam"})
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data["count"], 1)
        self.assertEqual(data["stores"][0]["slug"], "qadam")
        self.assertEqual(data["stores"][0]["floors"], ["1-qavat"])
        self.assertEqual(data["stores"][0]["url"], "/stores/qadam/")
        self.assertNotIn("photo_data", data["stores"][0])

    def test_unknown_category_is_404_json(self):
        response = self.client.get("/api/stores/", {"category": "yoq"})
        self.assertEqual(response.status_code, 404)
        self.assertIn("error", response.json())

    def test_limit_returns_429_with_retry_after(self):
        with self.settings(THROTTLE_LIMIT=3):
            codes = [self.client.get("/api/stores/").status_code for _ in range(5)]
        self.assertEqual(codes, [200, 200, 200, 429, 429])
        with self.settings(THROTTLE_LIMIT=3):
            blocked = self.client.get("/api/stores/")
        self.assertEqual(blocked["Retry-After"], "60")
        self.assertIn("error", blocked.json())

    def test_limit_is_per_ip_and_pages_show_a_friendly_429(self):
        with self.settings(THROTTLE_LIMIT=1):
            self.client.get("/stores/")
            page = self.client.get("/stores/")
            other = self.client.get("/stores/", REMOTE_ADDR="203.0.113.9")
        self.assertEqual(page.status_code, 429)
        self.assertContains(page, "Juda ko&#x27;p so&#x27;rov", status_code=429)
        self.assertEqual(other.status_code, 200)

    def test_health_is_not_limited(self):
        with self.settings(THROTTLE_LIMIT=1):
            codes = [self.client.get("/health").status_code for _ in range(4)]
        self.assertEqual(codes, [200] * 4)


class PhotoTests(TestCase):
    """Protects F6: only real images up to the size limit get into the database."""

    @classmethod
    def setUpTestData(cls):
        cls.boss = User.objects.create_superuser("boss", password="x")
        cls.store = make_store("Qadam", "qadam")

    def setUp(self):
        self.client.force_login(self.boss)
        self.url = f"/admin/catalog/store/{self.store.pk}/change/"

    def form(self, **extra):
        data = {
            "name": "Qadam", "slug": "qadam", "description": "", "opening_hours": "",
            "phone": "", "telegram_url": "",
        }
        data.update(extra)
        return data

    def upload(self, content, name="a.png", **extra):
        return self.client.post(self.url, self.form(photo=SimpleUploadedFile(name, content), **extra))

    def test_sniff_recognises_only_three_types(self):
        self.assertEqual(sniff_image_type(PNG), "image/png")
        self.assertEqual(sniff_image_type(JPEG), "image/jpeg")
        self.assertEqual(sniff_image_type(WEBP), "image/webp")
        self.assertEqual(sniff_image_type(b"<svg onload=alert(1)></svg>"), "")
        self.assertEqual(sniff_image_type(b"GIF89a" + b"\x00" * 20), "")
        self.assertEqual(sniff_image_type(b""), "")

    def test_good_photo_is_saved_and_served_safely(self):
        response = self.upload(PNG)
        self.assertEqual(response.status_code, 302)
        self.store.refresh_from_db()
        self.assertEqual(bytes(self.store.photo_data), PNG)
        self.assertEqual(self.store.photo_type, "image/png")
        served = self.client.get(f"/media/stores/{self.store.pk}/photo")
        self.assertEqual(served.status_code, 200)
        self.assertEqual(served["Content-Type"], "image/png")
        self.assertEqual(served["X-Content-Type-Options"], "nosniff")
        self.assertEqual(served.content, PNG)
        self.assertContains(self.client.get("/stores/qadam/"), f"/media/stores/{self.store.pk}/photo")

    def test_type_is_taken_from_the_bytes_not_from_the_name(self):
        self.upload(JPEG, name="rasm.png")
        self.store.refresh_from_db()
        self.assertEqual(self.store.photo_type, "image/jpeg")

    def test_script_disguised_as_image_is_refused(self):
        for content, name in ((b"<svg onload=alert(1)></svg>", "x.svg"), (b"<script>1</script>", "x.png")):
            response = self.upload(content, name=name)
            self.assertEqual(response.status_code, 200)  # the form is shown again with an error
            self.assertContains(response, "Faqat JPEG, PNG yoki WebP")
        self.store.refresh_from_db()
        self.assertFalse(self.store.photo_data)

    def test_too_large_photo_is_refused(self):
        response = self.upload(PNG + b"\x00" * MAX_PHOTO_BYTES)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "dan oshmasligi kerak")
        self.store.refresh_from_db()
        self.assertFalse(self.store.photo_data)

    def test_saving_without_a_new_file_keeps_the_photo(self):
        self.upload(PNG)
        self.client.post(self.url, self.form(description="yangi"))
        self.store.refresh_from_db()
        self.assertEqual(bytes(self.store.photo_data), PNG)
        self.assertEqual(self.store.description, "yangi")

    def test_photo_can_be_removed(self):
        self.upload(PNG)
        self.client.post(self.url, self.form(remove_photo="on"))
        self.store.refresh_from_db()
        self.assertFalse(self.store.photo_data)
        self.assertEqual(self.store.photo_type, "")
        self.assertEqual(self.client.get(f"/media/stores/{self.store.pk}/photo").status_code, 404)

    def test_missing_store_photo_is_404(self):
        self.assertEqual(self.client.get("/media/stores/999999/photo").status_code, 404)
        self.assertEqual(self.client.get(f"/media/stores/{self.store.pk}/photo").status_code, 404)

    def test_phone_and_telegram_are_checked(self):
        bad_phone = self.client.post(self.url, self.form(phone="<script>"))
        self.assertContains(bad_phone, "Telefon raqamida")
        bad_link = self.client.post(self.url, self.form(telegram_url="javascript:alert(1)"))
        self.assertEqual(bad_link.status_code, 200)
        self.store.refresh_from_db()
        self.assertEqual(self.store.telegram_url, "")
        good = self.client.post(self.url, self.form(phone="+998 90 123-45-67", telegram_url="https://t.me/qadam"))
        self.assertEqual(good.status_code, 302)

    def test_admin_list_and_form_open(self):
        self.upload(PNG)
        self.assertEqual(self.client.get("/admin/catalog/store/").status_code, 200)
        self.assertContains(self.client.get(self.url), f"/media/stores/{self.store.pk}/photo")


class SiteTextsTests(TestCase):
    """Protects F10: every text key used in a template exists in texts.py."""

    def test_all_template_keys_exist(self):
        import re
        used = set()
        for path in (settings.BASE_DIR / "templates").glob("*.html"):
            used.update(re.findall(r'\{% t "([a-z0-9_.]+)"', path.read_text(encoding="utf-8")))
        self.assertGreater(len(used), 20)
        missing = sorted(key for key in used if key not in TEXTS["uz"])
        self.assertEqual(missing, [])

    def test_python_keys_exist(self):
        for key in ("error.api_429", "error.api_not_found"):
            self.assertIn(key, TEXTS["uz"])

    def test_missing_key_does_not_crash(self):
        with self.assertLogs("catalog.texts", level="WARNING"):
            self.assertEqual(get_text("no.such.key"), "no.such.key")

    def test_parameters_are_filled(self):
        self.assertEqual(get_text("home.category_count", n=3), "3 ta do'kon")


class DemoBannerTests(TestCase):
    def test_banner_shown_only_when_demo_stores_exist(self):
        self.assertNotContains(self.client.get("/"), "demo-banner")
        make_store("Namuna", "namuna", is_demo=True)
        cache.clear()
        self.assertContains(self.client.get("/"), "demo-banner")
        self.assertContains(self.client.get("/stores/yoq/"), "demo-banner", status_code=404)


SQUARE = [[20, 30], [170, 30], [170, 230], [20, 230]]
SQUARE_2 = [[200, 30], [350, 30], [350, 230], [200, 230]]


class ShapeTests(TestCase):
    """Protects the map: only a valid polygon ever reaches the SVG."""

    def test_valid_square(self):
        self.assertEqual(len(parse_shape(SQUARE)), 4)
        geometry = zone_geometry(SQUARE)
        self.assertEqual(geometry["points"], "20,30 170,30 170,230 20,230")
        self.assertEqual((geometry["cx"], geometry["cy"], geometry["marker_y"]), ("95.0", "130.0", "96.0"))

    def test_bad_shapes_are_refused(self):
        bad = [
            None, [], "x", {"a": 1}, [[1, 2], [3, 4]], [[1, 2], [3, 4], [5]],
            [[1, 2], [3, 4], ["5", 6]], [[1, 2], [3, 4], [True, 6]],
            [[1, 2], [3, 4], [5001, 6]], [[1, 2], [3, 4], [-1, 6]],
            [[1, 2], [3, 4], [5, 501]], [[1, 2], [3, 4], [5, 6, 7]],
            [[1, 2], [3, 4], ['" onload="x', 6]],
        ]
        for shape in bad:
            self.assertIsNone(parse_shape(shape), shape)
            self.assertIsNone(zone_geometry(shape), shape)


class MapTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.f1 = Floor.objects.create(name="1-qavat", sort_order=1)
        cls.f2 = Floor.objects.create(name="2-qavat", sort_order=2)
        cls.cat = Category.objects.create(name="Poyabzal", slug="xarita-poyabzal")
        cls.a = make_store("Qadam", "qadam", cls.cat)
        cls.b = make_store("Lola", "lola")
        cls.c = make_store("Yolg'iz", "yolgiz")  # a store with no zone at all
        cls.za = Zone.objects.create(floor=cls.f1, store=cls.a, label="1-A1", shape=SQUARE)
        cls.zb = Zone.objects.create(floor=cls.f1, store=cls.b, label="1-A2", shape=SQUARE_2)
        cls.za2 = Zone.objects.create(floor=cls.f2, store=cls.a, label="2-A1", shape=SQUARE)

    def test_default_floor_is_the_first_and_all_zones_are_drawn(self):
        response = self.client.get("/map/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["floor"], self.f1)
        self.assertContains(response, 'points="20,30 170,30 170,230 20,230"')
        self.assertContains(response, 'href="/stores/qadam/"')
        self.assertContains(response, 'href="/stores/lola/"')
        self.assertNotContains(response, "is-selected")
        self.assertContains(response, "hidden")  # popup starts hidden

    def test_selected_store_is_highlighted_and_others_are_not(self):
        response = self.client.get("/map/", {"store": "qadam"})
        items = {item["store"].slug: item["selected"] for item in response.context["drawn"]}
        self.assertEqual(items, {"qadam": True, "lola": False})
        self.assertContains(response, "is-selected", count=1)
        self.assertContains(response, 'class="marker"')
        # Uzbek locale must not turn SVG numbers into "95,0" (a real bug found in the browser)
        self.assertContains(response, 'cx="95.0" cy="96.0"')
        self.assertNotRegex(response.content.decode(), r'(cx|cy|x|y)="\d+,\d')
        self.assertContains(response, "Joylashuvi: 1-qavat, 1-A1, 2-qavat, 2-A1")

    def test_store_on_another_floor_opens_its_own_floor(self):
        response = self.client.get("/map/", {"store": "qadam", "floor": self.f2.pk})
        self.assertEqual(response.context["floor"], self.f2)
        self.assertEqual([i["store"].slug for i in response.context["drawn"] if i["selected"]], ["qadam"])

    def test_note_when_selected_store_is_not_on_this_floor(self):
        response = self.client.get("/map/", {"store": "lola", "floor": self.f2.pk})
        self.assertContains(response, "bu qavatda emas")
        self.assertContains(response, f"?floor={self.f1.pk}&amp;store=lola")
        self.assertNotContains(response, "is-selected")

    def test_store_without_zone_gets_a_clear_message(self):
        response = self.client.get("/map/", {"store": "yolgiz"})
        self.assertContains(response, "xaritada joy belgilanmagan")
        self.assertNotContains(response, "is-selected")

    def test_bad_parameters_are_ignored(self):
        for params in ({"floor": "abc"}, {"floor": "9999"}, {"store": "yoq"}, {"floor": "-1", "store": "<x>"}):
            response = self.client.get("/map/", params)
            self.assertEqual(response.status_code, 200, params)
            self.assertEqual(response.context["floor"], self.f1, params)

    def test_list_fallback_links_every_store_of_the_floor(self):
        response = self.client.get("/map/", {"floor": self.f1.pk})
        self.assertEqual([s.name for s in response.context["stores_here"]], ["Lola", "Qadam"])
        self.assertContains(response, f"?floor={self.f1.pk}&amp;store=qadam")

    def test_zone_with_a_bad_shape_is_listed_but_not_drawn(self):
        Zone.objects.create(floor=self.f1, store=self.c, label="X", shape=[])
        response = self.client.get("/map/", {"floor": self.f1.pk})
        self.assertEqual(len(response.context["drawn"]), 2)
        self.assertIn("Yolg'iz", [s.name for s in response.context["stores_here"]])

    def test_store_names_are_escaped_in_the_svg(self):
        evil = make_store('"><script>alert(1)</script>', "evil")
        Zone.objects.create(floor=self.f1, store=evil, label="E", shape=SQUARE_2)
        response = self.client.get("/map/", {"floor": self.f1.pk})
        self.assertNotContains(response, "<script>alert(1)</script>")
        self.assertContains(response, "&lt;script&gt;")

    def test_no_floors_page_still_renders(self):
        Zone.objects.all().delete()
        Floor.objects.all().delete()
        response = self.client.get("/map/")
        self.assertContains(response, "Hozircha qavatlar qo&#x27;shilmagan")

    def test_map_matches_search_and_api(self):
        """Protects "search, filter and map show the same store" (Stage 3 DoD)."""
        api = self.client.get("/api/stores/", {"q": "qadam"}).json()["stores"][0]
        self.assertEqual(api["floors"], ["1-qavat", "2-qavat"])
        page = self.client.get("/stores/qadam/")
        self.assertContains(page, "1-qavat, 1-A1")
        self.assertContains(page, "2-qavat, 2-A1")
        self.assertContains(page, "/map/?store=qadam")
        drawn = self.client.get("/map/", {"store": "qadam", "floor": self.f2.pk}).context["drawn"]
        self.assertEqual([i["where"] for i in drawn if i["selected"]], ["2-qavat, 2-A1"])

    def test_store_card_hides_map_button_without_zone(self):
        self.assertNotContains(self.client.get("/stores/yolgiz/"), "/map/?store=")

    def test_map_accepts_get_only(self):
        self.assertEqual(self.client.post("/map/").status_code, 405)

    def test_seeded_demo_floors_have_plan_files_that_exist(self):
        call_command("seed_demo", verbosity=0)
        for floor in Floor.objects.filter(is_demo=True):
            self.assertTrue((settings.BASE_DIR / "static" / "plans" / floor.plan_file).is_file(), floor.plan_file)
        response = self.client.get("/map/", {"floor": Floor.objects.filter(is_demo=True).first().pk})
        self.assertEqual(response.status_code, 200)
        self.assertGreaterEqual(len(response.context["drawn"]), 10)


class ZoneAdminTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.boss = User.objects.create_superuser("boss", password="x")
        cls.floor = Floor.objects.create(name="1-qavat")
        cls.store = make_store("Qadam", "qadam")

    def post(self, shape):
        self.client.force_login(self.boss)
        return self.client.post("/admin/catalog/zone/add/", {
            "floor": self.floor.pk, "store": self.store.pk, "label": "A1", "shape": shape,
        })

    def test_valid_shape_is_saved(self):
        self.assertEqual(self.post("[[20,30],[170,30],[170,230]]").status_code, 302)
        self.assertEqual(Zone.objects.get().shape, [[20, 30], [170, 30], [170, 230]])

    def test_bad_shapes_are_refused(self):
        for shape in ("[[1,2],[3,4]]", '[["a",1],[2,3],[4,5]]', "[[1,2],[3,4],[99999,5]]", '"text"'):
            response = self.post(shape)
            self.assertEqual(response.status_code, 200, shape)
            self.assertContains(response, "Shakl noto")
        self.assertEqual(Zone.objects.count(), 0)


class PromotionsPageTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.store = make_store("Qadam", "qadam")
        cls.today = timezone.localdate()

    def promo(self, title, start=None, end=3):
        return Promotion.objects.create(
            store=self.store, title=title, terms="Shart <b>1</b>",
            starts_at=None if start is None else self.today + timedelta(days=start),
            ends_at=self.today + timedelta(days=end),
        )

    def test_current_soonest_ending_first_and_upcoming_listed_separately(self):
        self.promo("Uzoq", end=20)
        self.promo("Yaqin", end=1)
        self.promo("Eski", start=-30, end=-1)
        self.promo("Keyingi hafta", start=7, end=12)
        self.promo("Ertaga", start=1, end=4)
        response = self.client.get("/promotions/")
        self.assertEqual([p.title for p in response.context["promotions"]], ["Yaqin", "Uzoq"])
        self.assertEqual([p.title for p in response.context["upcoming"]], ["Ertaga", "Keyingi hafta"])
        self.assertNotContains(response, "Eski")
        self.assertContains(response, "Tez orada")
        self.assertContains(response, "dan boshlanadi")

    def test_no_upcoming_section_when_none(self):
        self.promo("Hozir")
        self.assertNotContains(self.client.get("/promotions/"), "Tez orada</h2>")

    def test_upcoming_promotion_is_not_current_on_home_or_store_card(self):
        self.promo("Keyingi hafta", start=7, end=12)
        self.assertNotContains(self.client.get("/"), "Keyingi hafta")
        self.assertNotContains(self.client.get("/stores/qadam/"), "Keyingi hafta")

    def test_promotion_starting_today_is_current_not_upcoming(self):
        self.promo("Bugun boshlandi", start=0, end=2)
        response = self.client.get("/promotions/")
        self.assertEqual([p.title for p in response.context["promotions"]], ["Bugun boshlandi"])
        self.assertEqual(response.context["upcoming"], [])

    def test_last_day_still_shows_and_next_day_hides(self):
        self.promo("Bugun tugaydi", end=0)
        self.assertContains(self.client.get("/promotions/"), "Bugun tugaydi")
        Promotion.objects.update(ends_at=self.today - timedelta(days=1))
        self.assertNotContains(self.client.get("/promotions/"), "Bugun tugaydi")

    def test_page_links_to_store_and_escapes_terms(self):
        self.promo("Aksiya")
        response = self.client.get("/promotions/")
        self.assertContains(response, 'href="/stores/qadam/"')
        self.assertContains(response, "Shart &lt;b&gt;1&lt;/b&gt;")

    def test_empty_state(self):
        self.assertContains(self.client.get("/promotions/"), "Hozircha faol aksiyalar yo&#x27;q")

    def test_get_only_and_menu_points_here(self):
        self.assertEqual(self.client.post("/promotions/").status_code, 405)
        self.assertContains(self.client.get("/"), 'href="/promotions/"')


class PromotionAdminTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.boss = User.objects.create_superuser("boss", password="x")
        cls.store = make_store("Qadam", "qadam")

    def post(self, start, end):
        self.client.force_login(self.boss)
        today = timezone.localdate()
        return self.client.post("/admin/catalog/promotion/add/", {
            "store": self.store.pk, "title": "A", "terms": "",
            "starts_at": (today + timedelta(days=start)).isoformat() if start is not None else "",
            "ends_at": (today + timedelta(days=end)).isoformat(),
        })

    def test_end_before_start_is_a_form_error_not_a_crash(self):
        response = self.post(start=5, end=1)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Promotion.objects.count(), 0)

    def test_valid_promotion_is_saved_and_list_opens(self):
        self.assertEqual(self.post(start=None, end=4).status_code, 302)
        self.assertEqual(self.client.get("/admin/catalog/promotion/").status_code, 200)


class DesignTests(TestCase):
    """Protects the redesign: placeholders, photo cards, gallery block, lazy images."""

    @classmethod
    def setUpTestData(cls):
        cls.floor = Floor.objects.create(name="2-qavat", sort_order=2)
        cls.plain = make_store("Namuna Kiyim", "namuna-kiyim")
        cls.pic = make_store("Rasmli", "rasmli", photo_data=PNG, photo_type="image/png")
        Zone.objects.create(floor=cls.floor, store=cls.plain, label="2-A1", shape=SQUARE)
        today = timezone.localdate()
        Promotion.objects.create(store=cls.pic, title="Rasmli aksiya", ends_at=today + timedelta(days=2))
        Promotion.objects.create(store=cls.plain, title="Rangsiz aksiya", ends_at=today + timedelta(days=2))

    def test_filters(self):
        from catalog.templatetags.site_ui import initials, tone
        self.assertEqual(initials("Namuna Kiyim A1"), "NK")
        self.assertEqual(initials("lola"), "L")
        self.assertEqual(initials("  "), "?")
        self.assertEqual(initials("123 456"), "?")
        self.assertEqual([tone(i) for i in (1, 2, 3, "x", None)], [1, 2, 0, 0, 0])

    def test_store_card_placeholder_and_photo(self):
        response = self.client.get("/stores/")
        self.assertContains(response, "<span>NK</span>")  # placeholder initials
        self.assertContains(response, f"/media/stores/{self.pic.pk}/photo?v=")
        self.assertContains(response, 'loading="lazy"')
        self.assertContains(response, "2-qavat</span>")  # floor badge
        self.assertContains(response, "/map/?store=namuna-kiyim")  # "view on map" link
        self.assertNotContains(response, "/map/?store=rasmli")  # no zone, no map link

    def test_store_page_cover_placeholder_and_photo(self):
        self.assertContains(self.client.get("/stores/namuna-kiyim/"), 'class="cover-ph tone-')
        page = self.client.get("/stores/rasmli/")
        self.assertContains(page, 'class="cover-img"')
        self.assertNotContains(page, "Galereya")  # one photo: the gallery block stays hidden

    def test_gallery_block_renders_for_several_photos_only(self):
        one = render_to_string("_gallery.html", {"photos": [1], "store": self.pic})
        self.assertNotIn("gallery-grid", one)
        many = render_to_string("_gallery.html", {"photos": [1, 2, 3], "store": self.pic})
        self.assertEqual(many.count("<img"), 3)
        self.assertIn("Galereya", many)
        self.assertEqual(many.count('loading="lazy"'), 3)

    def test_promotion_banners_use_store_photo_or_placeholder(self):
        for url in ("/", "/promotions/"):
            response = self.client.get(url)
            self.assertContains(response, f"/media/stores/{self.pic.pk}/photo?v=")
            self.assertContains(response, 'class="promo-bg promo-bg--ph tone-')

    def test_listing_pages_never_read_the_photo_column(self):
        """Photo bytes live in the database; pages that only show cards must not pull them."""
        from django.db import connection
        from django.test.utils import CaptureQueriesContext
        for url in ("/", "/promotions/", "/stores/", "/stores/rasmli/", "/api/stores/"):
            cache.clear()
            with CaptureQueriesContext(connection) as queries:
                self.assertEqual(self.client.get(url).status_code, 200)
            leaked = [q["sql"][:80] for q in queries if "photo_data" in q["sql"]]
            self.assertEqual(leaked, [], url)

    def test_header_has_three_zones(self):
        html = self.client.get("/").content.decode()
        for needle in ('class="header-left"', 'class="brand"', 'class="header-actions"', 'aria-label="Qidirish"'):
            self.assertIn(needle, html)


class StaticImagesTests(TestCase):
    def test_every_svg_file_is_valid_xml(self):
        """A stray "--" in an XML comment once made an SVG invalid and it showed no picture."""
        import xml.etree.ElementTree as ET
        files = sorted((settings.BASE_DIR / "static").rglob("*.svg"))
        self.assertGreaterEqual(len(files), 3)  # 3 floor plans
        for path in files:
            root = ET.parse(path).getroot()
            self.assertTrue(root.tag.endswith("svg"), path.name)


class DemoArtTests(TestCase):
    def test_seed_demo_gives_every_store_a_valid_small_logo(self):
        from django.core.management import call_command
        from catalog.images import MAX_PHOTO_BYTES, sniff_image_type
        call_command("seed_demo", verbosity=0)
        stores = Store.objects.filter(is_demo=True)
        self.assertEqual(stores.count(), 30)
        for store in stores:
            data = bytes(store.photo_data)
            self.assertEqual(sniff_image_type(data), "image/jpeg", store.slug)
            self.assertLessEqual(len(data), MAX_PHOTO_BYTES, store.slug)

    def test_hero_image_file_exists_and_is_used(self):
        from pathlib import Path
        base = Path(settings.BASE_DIR) / "static"
        self.assertTrue((base / "img" / "hero.jpg").exists())
        self.assertIn("hero.jpg", (base / "css" / "site.css").read_text(encoding="utf-8"))


class PhotoThrottleTests(TestCase):
    def test_photos_do_not_use_up_the_page_limit(self):
        from django.core.cache import cache
        from django.test import override_settings
        cache.clear()
        store = Store.objects.create(name="Rasmli X", slug="rasmli-x", photo_data=b"\xff\xd8\xff" + b"0" * 20, photo_type="image/jpeg")
        with override_settings(THROTTLE_LIMIT=3, THROTTLE_PHOTO_LIMIT=50):
            for _ in range(10):
                self.assertEqual(self.client.get(f"/media/stores/{store.pk}/photo").status_code, 200)
            self.assertEqual(self.client.get("/").status_code, 200)  # page budget untouched
        cache.clear()
