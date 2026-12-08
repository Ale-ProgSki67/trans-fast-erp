from django.urls import path

from . import views

urlpatterns = [
    path("", views.panel_operaciones, name="panel_operaciones"),
    path("despacho/<str:id_despacho>/confirmar/", views.confirmar_salida, name="confirmar_salida"),
]