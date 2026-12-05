from django.urls import path

from . import views, views_dss

urlpatterns = [
    path("", views.panel_mis, name="panel_mis"),
    path("simulador/", views_dss.simulador_dss, name="simulador_dss"),
]