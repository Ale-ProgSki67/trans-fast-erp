from django.urls import path
from . import views

urlpatterns = [
    path("", views.panel_mantenimiento, name="panel_mantenimiento"),
]