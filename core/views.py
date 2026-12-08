from datetime import datetime, time, timedelta

from django.shortcuts import render
from django.utils import timezone
from django.utils.dateparse import parse_date

from core.models import UnidadTransporte
from operaciones.models import Despacho


def _semaforo(valor):
    """Verde >= 90, amarillo 70-89, rojo < 70."""
    if valor >= 90:
        return "success"
    if valor >= 70:
        return "warning"
    return "danger"


def panel_mis(request):
    """Panel Gerencial (MIS): 2 indicadores calculados desde la base de datos."""
    hoy = timezone.localdate()

    # Período del indicador 2 (por defecto: últimos 30 días)
    hasta = parse_date(request.GET.get("hasta", "")) or hoy
    desde = parse_date(request.GET.get("desde", "")) or (hasta - timedelta(days=30))
    if desde > hasta:
        desde, hasta = hasta, desde

    # INDICADOR 1: Tasa de Disponibilidad de Flota (corte actual)
    total_unidades = UnidadTransporte.objects.count()
    operativas = UnidadTransporte.objects.filter(estado_unidad__nombre="OPERATIVA").count()
    disponibilidad = round(operativas / total_unidades * 100, 1) if total_unidades else 0.0
    unidades_taller = (
        UnidadTransporte.objects.exclude(estado_unidad__nombre="OPERATIVA")
        .select_related("estado_unidad")
        .order_by("numero_disco")
    )

    # INDICADOR 2: Cumplimiento de Despachos Programados (período)
    inicio = timezone.make_aware(datetime.combine(desde, time.min))
    fin = timezone.make_aware(datetime.combine(hasta + timedelta(days=1), time.min))
    despachos = Despacho.objects.filter(
        fecha_hora_programada__gte=inicio,
        fecha_hora_programada__lt=fin,
    )
    total_despachos = despachos.count()
    completados = despachos.filter(estado_despacho__nombre="COMPLETADO").count()
    pendientes = despachos.filter(estado_despacho__nombre="PROGRAMADO").count()
    rechazados = despachos.filter(estado_despacho__nombre="RECHAZADO").count()
    cumplimiento = round(completados / total_despachos * 100, 1) if total_despachos else 0.0

    contexto = {
        "hoy": hoy,
        "desde": desde,
        "hasta": hasta,
        "total_unidades": total_unidades,
        "operativas": operativas,
        "disponibilidad": disponibilidad,
        "sem_disponibilidad": _semaforo(disponibilidad),
        "unidades_taller": unidades_taller,
        "total_despachos": total_despachos,
        "completados": completados,
        "pendientes": pendientes,
        "rechazados": rechazados,
        "cumplimiento": cumplimiento,
        "sem_cumplimiento": _semaforo(cumplimiento),
    }
    return render(request, "core/panel_mis.html", contexto)