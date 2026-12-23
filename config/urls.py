from django.contrib import admin
from django.urls import path

from web import views

urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("empresa/<str:symbol>/", views.empresa, name="empresa"),
    path("empresa/<str:symbol>/csv/", views.empresa_csv, name="empresa_csv"),
    path("comparar/", views.comparar, name="comparar"),
    path("comparar/csv/", views.comparar_csv, name="comparar_csv"),
    path("comparar/ia/", views.comparar_ia, name="comparar_ia"),
    path("metodologia/", views.metodologia, name="metodologia"),
    path("calidad/", views.calidad, name="calidad"),
    path("admin/", admin.site.urls),
]
