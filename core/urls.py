from django.urls import path

from . import views

urlpatterns = [
    path("", views.panel_mis, name="panel_mis"),
]