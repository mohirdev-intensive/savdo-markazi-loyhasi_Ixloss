"""Fill the database with INVENTED demo data (PRD F11, OQ 1-2).

Everything created here has is_demo=True. Running the command again first
removes the old demo rows (and only those), then creates them anew, so real
data entered by administrators is never touched or duplicated.

The numbers (3 floors, 30 stores, 8 categories) are an ASSUMPTION: the real
counts are still open questions (OQ 1-2). Store names are generic on purpose:
no real brand is used.

Zone shapes are rectangles in a 1000 x 500 SVG coordinate space; the floor
plan files themselves are a separate open question (OQ 28, OQ 36).
"""
from datetime import date, timedelta
from pathlib import Path

from django.core.management.base import BaseCommand
from django.db import transaction

from catalog.models import Category, Floor, Promotion, Store, Zone

CATEGORIES = [
    ("Kiyim", "kiyim"),
    ("Poyabzal", "poyabzal"),
    ("Elektronika", "elektronika"),
    ("Bolalar uchun", "bolalar-uchun"),
    ("Oziq-ovqat va kafe", "oziq-ovqat-va-kafe"),
    ("Go'zallik", "gozallik"),
    ("Uy-ro'zg'or", "uy-rozgor"),
    ("Sport", "sport"),
]

FLOORS = ["1-qavat", "2-qavat", "3-qavat"]
STORES_PER_FLOOR = 10
COLUMNS, ROWS = 6, 2  # 12 cells per floor: 10 for stores, 2 spare for extra zones
CELL_W, CELL_H, GAP = 150, 200, 10
LETTERS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
ART_DIR = Path(__file__).resolve().parents[2] / "demo_art"  # invented logos, see demo_art/make_art.py

# store index -> (extra floor index, cell index): stores that also occupy a
# second zone, to exercise the "one store, several zones" rule.
EXTRA_ZONES = {
    0: (1, 10),   # first store of floor 1 also has a zone on floor 2
    5: (0, 11),   # a second zone on the same floor
    15: (2, 10),  # a store of floor 2 also has a zone on floor 3
}


def cell_polygon(cell):
    col, row = cell % COLUMNS, cell // COLUMNS
    x = 20 + col * (CELL_W + GAP)
    y = 30 + row * (CELL_H + 2 * GAP + 20)
    return [[x, y], [x + CELL_W, y], [x + CELL_W, y + CELL_H], [x, y + CELL_H]]


class Command(BaseCommand):
    help = "Create (or recreate) invented demo data: floors, categories, stores, zones, promotions."

    @transaction.atomic
    def handle(self, *args, **options):
        # Remove old demo rows only. Zones first: floors are PROTECTed.
        Zone.objects.filter(is_demo=True).delete()
        Promotion.objects.filter(is_demo=True).delete()
        Store.objects.filter(is_demo=True).delete()
        Category.objects.filter(is_demo=True).delete()
        Floor.objects.filter(is_demo=True).delete()

        floors = [
            Floor.objects.create(name=name, sort_order=i + 1, plan_file=f"floor-{i + 1}.svg", is_demo=True)
            for i, name in enumerate(FLOORS)
        ]
        categories = [
            Category.objects.create(name=name, slug=slug, is_demo=True)
            for name, slug in CATEGORIES
        ]

        stores = []
        for n in range(len(FLOORS) * STORES_PER_FLOOR):
            floor_index, cell = divmod(n, STORES_PER_FLOOR)
            main_category = categories[n % len(categories)]
            kind = main_category.name.split()[0]
            letter = LETTERS[n % len(LETTERS)]
            store = Store.objects.create(
                name=f"Namuna {kind} {letter}{n // len(LETTERS) + 1}",
                slug=f"namuna-{main_category.slug}-{n + 1}",
                description="Bu do'kon to'qib chiqarilgan demo ma'lumot. Haqiqiy do'kon emas.",
                opening_hours="10:00–22:00",
                is_demo=True,
            )
            logo = ART_DIR / f"store-{n + 1:02d}.jpg"
            if logo.exists():
                store.photo_data = logo.read_bytes()
                store.photo_type = "image/jpeg"
                store.save(update_fields=["photo_data", "photo_type"])
            store.categories.add(main_category)
            if n % 4 == 0:  # some stores belong to two categories
                store.categories.add(categories[(n + 3) % len(categories)])
            stores.append(store)
            Zone.objects.create(
                floor=floors[floor_index], store=store,
                label=f"{floor_index + 1}-{LETTERS[cell // 2]}{cell % 2 + 1}",
                shape=cell_polygon(cell), is_demo=True,
            )

        for store_index, (floor_index, cell) in EXTRA_ZONES.items():
            Zone.objects.create(
                floor=floors[floor_index], store=stores[store_index],
                label=f"{floor_index + 1}-X{cell}",
                shape=cell_polygon(cell), is_demo=True,
            )

        today = date.today()
        promotions = [
            (1, "Namuna aksiya: mavsum chegirmasi", "Demo shart: ma'lumot to'qib chiqarilgan.", -5, 20),
            (4, "Namuna aksiya: ikkinchisi sovg'a", "Demo shart: ma'lumot to'qib chiqarilgan.", -2, 10),
            (8, "Namuna aksiya: hafta oxiri narxlari", "Demo shart: ma'lumot to'qib chiqarilgan.", 0, 3),
            (12, "Namuna aksiya: yangi kolleksiya", "Demo shart: ma'lumot to'qib chiqarilgan.", -1, 30),
            (19, "Namuna aksiya: muddati o'tgan", "Demo shart: ma'lumot to'qib chiqarilgan.", -40, -10),
            (23, "Namuna aksiya: tez orada boshlanadi", "Demo shart: ma'lumot to'qib chiqarilgan.", 7, 21),
        ]
        for store_index, title, terms, start, end in promotions:
            Promotion.objects.create(
                store=stores[store_index], title=title, terms=terms,
                starts_at=today + timedelta(days=start),
                ends_at=today + timedelta(days=end), is_demo=True,
            )

        self.stdout.write(self.style.SUCCESS(
            f"Demo data ready: {len(floors)} floors, {len(categories)} categories, "
            f"{Store.objects.filter(is_demo=True).count()} stores, "
            f"{Zone.objects.filter(is_demo=True).count()} zones, "
            f"{Promotion.objects.filter(is_demo=True).count()} promotions (all marked is_demo)."
        ))
