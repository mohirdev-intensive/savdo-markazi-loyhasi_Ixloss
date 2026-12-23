"""Data model of the mall portal (see docs/ARCHITECTURE.md, section 3).

Relations:
- Store <-> Category: many-to-many (Django creates the join table).
- Store -> Zone: one-to-many; a zone belongs to exactly one store, a store
  may have several zones, also on different floors.
- Floor -> Zone: one-to-many.
- Store -> Promotion: one-to-many.

Every content table has `is_demo`, so invented data is always marked and can
be removed before real data is entered (PRD F11).
"""
from django.db import models
from django.db.models import F, Q


class Floor(models.Model):
    name = models.CharField("Nomi", max_length=100)
    sort_order = models.PositiveIntegerField("Tartib raqami", default=0)
    plan_file = models.CharField(
        "Reja fayli", max_length=200, blank=True,
        help_text="static/plans/ ichidagi SVG fayl nomi",
    )
    is_demo = models.BooleanField("Demo ma'lumot", default=False)

    class Meta:
        ordering = ["sort_order", "id"]
        verbose_name = "Qavat"
        verbose_name_plural = "Qavatlar"

    def __str__(self) -> str:
        return self.name


class Category(models.Model):
    name = models.CharField("Nomi", max_length=100)
    slug = models.SlugField("URL nomi", max_length=100, unique=True)
    is_demo = models.BooleanField("Demo ma'lumot", default=False)

    class Meta:
        ordering = ["name"]
        verbose_name = "Kategoriya"
        verbose_name_plural = "Kategoriyalar"

    def __str__(self) -> str:
        return self.name


class Store(models.Model):
    name = models.CharField("Nomi", max_length=150)
    slug = models.SlugField("URL nomi", max_length=150, unique=True)
    description = models.TextField("Tavsif", blank=True)
    # Free text for now; the format is an open question (OQ 30).
    opening_hours = models.CharField("Ish vaqti", max_length=200, blank=True)
    phone = models.CharField("Telefon", max_length=32, blank=True)
    telegram_url = models.URLField("Telegram havolasi", blank=True)
    # One photo per store, kept in the database (decision: images in DB).
    # Size and type are limited when uploading (a later stage).
    photo_data = models.BinaryField("Rasm", null=True, blank=True)
    photo_type = models.CharField("Rasm turi", max_length=50, blank=True)
    categories = models.ManyToManyField(
        Category, related_name="stores", blank=True, verbose_name="Kategoriyalar",
    )
    is_demo = models.BooleanField("Demo ma'lumot", default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "Do'kon"
        verbose_name_plural = "Do'konlar"

    def __str__(self) -> str:
        return self.name


class Zone(models.Model):
    # PROTECT: deleting a floor by mistake must not silently wipe its zones.
    floor = models.ForeignKey(
        Floor, on_delete=models.PROTECT, related_name="zones", verbose_name="Qavat",
    )
    # store is mandatory: an empty zone without a store is not allowed
    # (ASSUMPTION, OQ 29). A store without zones is allowed.
    store = models.ForeignKey(
        Store, on_delete=models.CASCADE, related_name="zones", verbose_name="Do'kon",
    )
    label = models.CharField("Belgi", max_length=50, blank=True)
    # Polygon points in the floor plan's SVG coordinates, as JSON (ASSUMPTION).
    shape = models.JSONField("Shakl (SVG nuqtalari)", default=list, blank=True)
    is_demo = models.BooleanField("Demo ma'lumot", default=False)

    class Meta:
        ordering = ["floor__sort_order", "id"]
        verbose_name = "Zona"
        verbose_name_plural = "Zonalar"

    def __str__(self) -> str:
        return f"{self.store} ({self.floor})"


class Promotion(models.Model):
    store = models.ForeignKey(
        Store, on_delete=models.CASCADE, related_name="promotions", verbose_name="Do'kon",
    )
    title = models.CharField("Sarlavha", max_length=200)
    terms = models.TextField("Shartlari", blank=True)
    starts_at = models.DateField("Boshlanish sanasi", null=True, blank=True)
    ends_at = models.DateField("Tugash sanasi")
    is_demo = models.BooleanField("Demo ma'lumot", default=False)

    class Meta:
        ordering = ["ends_at", "id"]
        verbose_name = "Aksiya"
        verbose_name_plural = "Aksiyalar"
        constraints = [
            models.CheckConstraint(
                condition=Q(starts_at__isnull=True) | Q(ends_at__gte=F("starts_at")),
                name="promotion_ends_after_start",
            ),
        ]

    def __str__(self) -> str:
        return self.title
