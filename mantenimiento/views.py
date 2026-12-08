from datetime import date

from django.contrib import messages
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render

from core.models import EstadoUnidad, UnidadTransporte

from .models import EstadoOrden, OrdenMantenimiento, TipoMantenimiento


def _asegurar_catalogos_mantenimiento():
    """Garantiza que existan los catálogos base (evita errores en una base de datos nueva)."""
    estados_unidad = {
        nombre: EstadoUnidad.objects.get_or_create(nombre=nombre)[0]
        for nombre in ("OPERATIVA", "EN_TALLER")
    }
    estados_orden = {
        nombre: EstadoOrden.objects.get_or_create(nombre=nombre)[0]
        for nombre in ("ABIERTA", "CERRADA")
    }
    for nombre, descripcion in (
        ("PREVENTIVO", "Mantenimiento programado por kilometraje"),
        ("CORRECTIVO", "Reparación por falla reportada"),
    ):
        TipoMantenimiento.objects.get_or_create(
            nombre=nombre, defaults={"descripcion": descripcion}
        )
    return estados_unidad, estados_orden


def panel_mantenimiento(request):
    estados_unidad, estados_orden = _asegurar_catalogos_mantenimiento()

    if request.method == "POST":
        accion = request.POST.get("accion")

        if accion == "crear_orden":
            unidad_id = request.POST.get("unidad_id")
            tipo_id = request.POST.get("tipo_id")
            falla = request.POST.get("descripcion_falla", "").strip()

            if not unidad_id or not tipo_id or not falla:
                messages.error(
                    request,
                    "Debe seleccionar la unidad, el tipo de mantenimiento y describir la falla o trabajo.",
                )
                return redirect("panel_mantenimiento")

            unidad = get_object_or_404(UnidadTransporte, pk=unidad_id)
            tipo = get_object_or_404(TipoMantenimiento, pk=tipo_id)

            if unidad.estado_unidad == estados_unidad["EN_TALLER"]:
                messages.warning(
                    request,
                    f"La unidad {unidad.placa} ya se encuentra bloqueada en taller.",
                )
                return redirect("panel_mantenimiento")

            with transaction.atomic():
                orden = OrdenMantenimiento.objects.create(
                    unidad=unidad,
                    tipo_mantenimiento=tipo,
                    estado_orden=estados_orden["ABIERTA"],
                    descripcion_falla=falla,
                )
                unidad.estado_unidad = estados_unidad["EN_TALLER"]
                unidad.orden_bloqueo_id = orden.id_orden
                unidad.save()

            messages.warning(
                request,
                f"Orden ORD-{orden.id_orden:03d} creada. Unidad {unidad.placa} marcada como "
                f"EN_TALLER y BLOQUEADA para despacho.",
            )
            return redirect("panel_mantenimiento")

        if accion == "cerrar_orden":
            orden = get_object_or_404(
                OrdenMantenimiento.objects.select_related("unidad", "estado_orden"),
                pk=request.POST.get("orden_id"),
            )

            if orden.estado_orden == estados_orden["CERRADA"]:
                messages.warning(
                    request,
                    f"La orden ORD-{orden.id_orden:03d} ya estaba cerrada.",
                )
                return redirect("panel_mantenimiento")

            with transaction.atomic():
                orden.estado_orden = estados_orden["CERRADA"]
                orden.fecha_cierre = date.today()
                orden.save()

                unidad = orden.unidad
                unidad.estado_unidad = estados_unidad["OPERATIVA"]
                unidad.orden_bloqueo_id = None
                unidad.save()

            messages.success(
                request,
                f"Orden ORD-{orden.id_orden:03d} cerrada. Unidad {unidad.placa} liberada y "
                f"disponible (OPERATIVA).",
            )
            return redirect("panel_mantenimiento")

        return redirect("panel_mantenimiento")

    context = {
        "unidades": UnidadTransporte.objects.select_related("estado_unidad").all(),
        "tipos": TipoMantenimiento.objects.all(),
        "ordenes": OrdenMantenimiento.objects.select_related(
            "unidad", "tipo_mantenimiento", "estado_orden"
        ).order_by("-id_orden"),
    }
    return render(request, "mantenimiento/panel.html", context)