from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User

from .models import Category, Floor, Promotion, Store, Zone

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


@admin.register(Store)
class StoreAdmin(admin.ModelAdmin):
    list_display = ("name", "category_list", "is_demo", "updated_at")
    list_filter = ("is_demo", "categories")
    search_fields = ("name", "description")
    prepopulated_fields = {"slug": ("name",)}
    filter_horizontal = ("categories",)

    @admin.display(description="Kategoriyalar")
    def category_list(self, obj):
        return ", ".join(c.name for c in obj.categories.all())

    def get_queryset(self, request):
        return super().get_queryset(request).prefetch_related("categories")


@admin.register(Zone)
class ZoneAdmin(admin.ModelAdmin):
    list_display = ("label", "store", "floor", "is_demo")
    list_filter = ("floor", "is_demo")
    search_fields = ("label", "store__name")


@admin.register(Promotion)
class PromotionAdmin(admin.ModelAdmin):
    list_display = ("title", "store", "starts_at", "ends_at", "is_demo")
    list_filter = ("is_demo",)
    search_fields = ("title", "store__name")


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
