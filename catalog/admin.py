import re

from django import forms
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.utils import timezone
from django.utils.html import format_html

from .images import MAX_PHOTO_BYTES, read_photo
from .models import Category, Floor, Promotion, Store, Zone
from .services import PLAN_HEIGHT, PLAN_WIDTH, parse_shape

admin.site.site_header = "Savdo markazi: boshqaruv paneli"
admin.site.site_title = "Savdo markazi"
admin.site.index_title = "Boshqaruv"


@admin.register(Floor)
class FloorAdmin(admin.ModelAdmin):
    list_display = ("name", "sort_order", "plan_file", "is_demo")
    list_filter = ("is_demo",)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "is_demo")
    list_filter = ("is_demo",)
    search_fields = ("name",)
    prepopulated_fields = {"slug": ("name",)}


PHONE_RE = re.compile(r"^\+?[0-9][0-9 ()\-]{5,30}$")


class StoreAdminForm(forms.ModelForm):
    """Store form with a photo upload that is checked before it is saved (F6)."""

    photo = forms.FileField(
        label="Rasm",
        required=False,
        help_text=f"JPEG, PNG yoki WebP, {MAX_PHOTO_BYTES // 1024} KB gacha.",
    )
    remove_photo = forms.BooleanField(label="Hozirgi rasmni o'chirish", required=False)

    class Meta:
        model = Store
        fields = "__all__"

    def clean_phone(self):
        phone = self.cleaned_data["phone"].strip()
        if phone and not PHONE_RE.match(phone):
            raise ValidationError("Telefon raqamida faqat raqam, bo'sh joy, +, -, ( ) bo'lishi mumkin.")
        return phone

    def clean_telegram_url(self):
        url = self.cleaned_data["telegram_url"].strip()
        if url and not url.lower().startswith(("https://", "http://")):
            raise ValidationError("Havola https:// bilan boshlanishi kerak.")
        return url

    def clean_photo(self):
        upload = self.cleaned_data.get("photo")
        if not upload:
            return None
        # Raises ValidationError for a wrong type or a too large file.
        self._photo_data, self._photo_type = read_photo(upload)
        return upload

    def save(self, commit=True):
        store = super().save(commit=False)
        if self.cleaned_data.get("photo"):
            store.photo_data = self._photo_data
            store.photo_type = self._photo_type
        elif self.cleaned_data.get("remove_photo"):
            store.photo_data = None
            store.photo_type = ""
        if commit:
            store.save()
            self.save_m2m()
        return store


@admin.register(Store)
class StoreAdmin(admin.ModelAdmin):
    form = StoreAdminForm
    list_display = ("name", "category_list", "has_photo", "is_demo", "updated_at")
    list_filter = ("is_demo", "categories")
    search_fields = ("name", "description")
    prepopulated_fields = {"slug": ("name",)}
    filter_horizontal = ("categories",)
    readonly_fields = ("photo_preview",)
    fields = (
        "name", "slug", "categories", "description", "opening_hours", "phone",
        "telegram_url", "photo_preview", "photo", "remove_photo", "is_demo",
    )

    @admin.display(description="Kategoriyalar")
    def category_list(self, obj):
        return ", ".join(c.name for c in obj.categories.all())

    @admin.display(description="Rasm", boolean=True)
    def has_photo(self, obj):
        return bool(obj.photo_type)

    @admin.display(description="Hozirgi rasm")
    def photo_preview(self, obj):
        if obj and obj.pk and obj.photo_type:
            return format_html('<img src="/media/stores/{}/photo" alt="" style="max-width:240px;height:auto">', obj.pk)
        return "Rasm yuklanmagan"

    def get_queryset(self, request):
        # Never load the photo bytes for the list; the preview reads them by URL.
        return super().get_queryset(request).defer("photo_data").prefetch_related("categories")


class ZoneAdminForm(forms.ModelForm):
    class Meta:
        model = Zone
        fields = "__all__"
        help_texts = {
            "shape": f"Kamida 3 nuqta, har biri [x, y], 0 ≤ x ≤ {PLAN_WIDTH}, 0 ≤ y ≤ {PLAN_HEIGHT}. "
                     "Masalan: [[20,30],[170,30],[170,230],[20,230]]. Bo'sh qoldirsa zona xaritada chizilmaydi.",
        }

    def clean_shape(self):
        shape = self.cleaned_data.get("shape")
        if shape in (None, [], ""):
            return []
        if parse_shape(shape) is None:
            raise ValidationError(
                f"Shakl noto'g'ri: kamida 3 ta [x, y] nuqta, sonlar 0..{PLAN_WIDTH} va 0..{PLAN_HEIGHT} oralig'ida."
            )
        return shape


@admin.register(Zone)
class ZoneAdmin(admin.ModelAdmin):
    form = ZoneAdminForm
    list_display = ("label", "store", "floor", "is_demo")
    list_filter = ("floor", "is_demo")
    search_fields = ("label", "store__name")


@admin.register(Promotion)
class PromotionAdmin(admin.ModelAdmin):
    list_display = ("title", "store", "starts_at", "ends_at", "is_current", "is_demo")
    list_filter = ("is_demo", "ends_at")
    search_fields = ("title", "store__name")
    date_hierarchy = "ends_at"
    autocomplete_fields = ("store",)

    @admin.display(description="Hozir amalda", boolean=True)
    def is_current(self, obj):
        today = timezone.localdate()
        return (obj.starts_at is None or obj.starts_at <= today) and obj.ends_at >= today

    def get_queryset(self, request):
        return super().get_queryset(request).select_related("store")


# The head admin may manage other admins, but must not be able to turn
# anyone into a superuser, change raw permissions, or touch superusers.
admin.site.unregister(User)


@admin.register(User)
class RestrictedUserAdmin(UserAdmin):
    def get_queryset(self, request):
        queryset = super().get_queryset(request)
        if request.user.is_superuser:
            return queryset
        return queryset.filter(is_superuser=False)

    def get_readonly_fields(self, request, obj=None):
        readonly = list(super().get_readonly_fields(request, obj))
        if not request.user.is_superuser:
            readonly += ["is_superuser", "user_permissions"]
        return readonly
