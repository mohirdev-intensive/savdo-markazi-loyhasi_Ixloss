from django.contrib import admin
from django.urls import path

from catalog import views

handler404 = "catalog.views.not_found"

urlpatterns = [
    path("", views.home, name="home"),
    path("stores/", views.store_list, name="store_list"),
    path("stores/<slug:slug>/", views.store_detail, name="store_detail"),
    path("promotions/", views.promotions, name="promotions"),
    path("map/", views.floor_map, name="floor_map"),
    path("media/stores/<int:pk>/photo", views.store_photo, name="store_photo"),
    path("api/stores/", views.api_stores, name="api_stores"),
    path("admin/", admin.site.urls),
    path("health", views.health, name="health"),
]
