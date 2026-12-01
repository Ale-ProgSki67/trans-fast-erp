from datetime import date
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db import transaction
from core.models import UnidadTransporte, EstadoUnidad
from .models import OrdenMantenimiento, TipoMantenimiento, EstadoOrden

def panel_mantenimiento(request):
    estado_abierta = EstadoOrden.objects.get(nombre="ABIERTA")
    estado_cerrada = EstadoOrden.objects.get(nombre="CERRADA")
    estado_taller = EstadoUnidad.objects.get(nombre="EN_TALLER")
    estado_operativa = EstadoUnidad.objects.get(nombre="OPERATIVA")

    if request.method == "POST":
        accion = request.POST.get("accion")

        if accion == "crear_orden":
            unidad_id = request.POST.get("unidad_id")
            tipo_id = request.POST.get("tipo_id")
            falla = request.POST.get("descripcion_falla", "").strip()

            unidad = get_object_or_404(UnidadTransporte, pk=unidad_id)
            tipo = get_object_or_404(TipoMantenimiento, pk=tipo_id)

            if unidad.estado_unidad == estado_taller:
                messages.warning(request, f"La unidad {unidad.placa} ya se encuentra bloqueada en taller.")
                return redirect("panel_mantenimiento")

            with transaction.atomic():
                orden = OrdenMantenimiento.objects.create(
                    unidad=unidad,
                    tipo_mantenimiento=tipo,
                    estado_orden=estado_abierta,
                    descripcion_falla=falla,
                )
                unidad.estado_unidad = estado_taller
                unidad.orden_bloqueo_id = orden.id_orden
                unidad.save()

            messages.error(
                request,
                f"Orden ORD-{orden.id_orden:03d} creada. Unidad {unidad.placa} marcada como EN_TALLER y BLOQUEADA para despacho."
            )

        elif accion == "cerrar_orden":
            orden_id = request.POST.get("orden_id")
            orden = get_object_or_404(OrdenMantenimiento, pk=orden_id)

            with transaction.atomic():
                orden.estado_orden = estado_cerrada
                orden.fecha_cierre = date.today()
                orden.save()

                unidad = orden.unidad
                unidad.estado_unidad = estado_operativa
                unidad.orden_bloqueo_id = None
                unidad.save()

            messages.success(
                request,
                f"Orden ORD-{orden.id_orden:03d} cerrada. Unidad {unidad.placa} liberada y disponible (OPERATIVA)."
            )
            return redirect("panel_mantenimiento")

    context = {
        "unidades": UnidadTransporte.objects.select_related("estado_unidad").all(),
        "tipos": TipoMantenimiento.objects.all(),
        "ordenes": OrdenMantenimiento.objects.select_related("unidad", "tipo_mantenimiento", "estado_orden").order_by("-id_orden"),
    }
    return render(request, "mantenimiento/panel.html", context)