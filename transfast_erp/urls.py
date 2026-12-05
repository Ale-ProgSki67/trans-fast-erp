from django.contrib import admin
from django.urls import include, path
from django.views.generic import RedirectView

urlpatterns = [
    path("admin/", admin.site.urls),
    path("mantenimiento/", include("mantenimiento.urls")),
    path("operaciones/", include("operaciones.urls")),
    path("gerencial/", include("core.urls")),
    path("", RedirectView.as_view(url="/mantenimiento/")),
]