from datetime import date

from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.utils.dateparse import parse_date, parse_datetime

from core.models import Conductor, EstadoConductor, Licencia, TipoLicencia, UnidadTransporte
from operaciones.models import Despacho, EstadoDespacho, Ruta


def _asegurar_catalogos_operaciones():
    """Garantiza que existan los catálogos base de Operaciones y RRHH."""
    estados_despacho = {}
    for nombre in ("PROGRAMADO", "COMPLETADO", "RECHAZADO"):
        obj, _ = EstadoDespacho.objects.get_or_create(nombre=nombre)
        estados_despacho[nombre] = obj

    for nombre in ("ACTIVO", "INACTIVO"):
        EstadoConductor.objects.get_or_create(nombre=nombre)

    tipos_default = [
        ("C", "Licencia profesional tipo C"),
        ("D", "Licencia profesional tipo D (Transporte de pasajeros)"),
        ("E", "Licencia profesional tipo E (Vehículos pesados)"),
    ]
    for codigo, descripcion in tipos_default:
        TipoLicencia.objects.get_or_create(
            codigo=codigo, defaults={"descripcion": descripcion}
        )

    return estados_despacho


def panel_operaciones(request):
    """Panel principal de Operaciones, Despacho (TPS) y control de RRHH."""
    estados_despacho = _asegurar_catalogos_operaciones()
    hoy = timezone.localdate()

    if request.method == "POST":
        accion = request.POST.get("accion")

        # 1. CREAR RUTA
        if accion == "crear_ruta":
            codigo = request.POST.get("codigo_ruta", "").strip().upper()
            nombre = request.POST.get("nombre_ruta", "").strip()
            frecuencia = request.POST.get("frecuencia_minutos", "10")
            demanda = request.POST.get("demanda_hora_pico", "200")

            if not codigo or not nombre:
                messages.error(request, "Debe ingresar el código y el nombre de la ruta.")
            elif Ruta.objects.filter(codigo_ruta=codigo).exists():
                messages.warning(request, f"La ruta con código {codigo} ya existe.")
            else:
                Ruta.objects.create(
                    codigo_ruta=codigo,
                    nombre_ruta=nombre,
                    frecuencia_minutos=int(frecuencia or 10),
                    demanda_hora_pico=int(demanda or 200),
                )
                messages.success(request, f"Ruta {codigo} - {nombre} registrada correctamente.")
            return redirect("panel_operaciones")

        # 2. CREAR CONDUCTOR Y LICENCIA (RRHH)
        if accion == "crear_conductor":
            cedula = request.POST.get("cedula", "").strip()
            nombres = request.POST.get("nombres", "").strip()
            apellidos = request.POST.get("apellidos", "").strip()
            estado_id = request.POST.get("estado_conductor")
            tipo_licencia_id = request.POST.get("tipo_licencia")
            fecha_emision = parse_date(request.POST.get("fecha_emision", ""))
            fecha_vencimiento = parse_date(request.POST.get("fecha_vencimiento", ""))

            if not all([cedula, nombres, apellidos, estado_id, tipo_licencia_id, fecha_emision, fecha_vencimiento]):
                messages.error(request, "Complete todos los campos del conductor y su licencia.")
            elif Conductor.objects.filter(cedula=cedula).exists():
                messages.warning(request, f"Ya existe un conductor registrado con la cédula {cedula}.")
            else:
                estado_cond = get_object_or_404(EstadoConductor, pk=estado_id)
                tipo_lic = get_object_or_404(TipoLicencia, pk=tipo_licencia_id)
                conductor = Conductor.objects.create(
                    cedula=cedula,
                    nombres=nombres,
                    apellidos=apellidos,
                    estado_conductor=estado_cond,
                )
                Licencia.objects.create(
                    conductor=conductor,
                    tipo_licencia=tipo_lic,
                    fecha_emision=fecha_emision,
                    fecha_vencimiento=fecha_vencimiento,
                )
                messages.success(
                    request,
                    f"Conductor {conductor.nombres} {conductor.apellidos} registrado con licencia Tipo {tipo_lic.codigo}.",
                )
            return redirect("panel_operaciones")

        # 3. REGISTRAR DESPACHO (CON REGLA DE BLOQUEO Y EXCEPCIÓN)
        if accion == "crear_despacho":
            ruta_id = request.POST.get("ruta")
            unidad_id = request.POST.get("unidad")
            conductor_id = request.POST.get("conductor")
            fecha_raw = request.POST.get("fecha_hora_programada", "")

            fecha_prog = parse_datetime(fecha_raw)
            if not all([ruta_id, unidad_id, conductor_id]) or fecha_prog is None:
                messages.error(
                    request,
                    "Debe seleccionar Ruta, Unidad, Conductor y Fecha/Hora programada.",
                )
                return redirect("panel_operaciones")

            if timezone.is_naive(fecha_prog):
                fecha_prog = timezone.make_aware(fecha_prog)

            ruta = get_object_or_404(Ruta, pk=ruta_id)
            unidad = get_object_or_404(UnidadTransporte, pk=unidad_id)
            conductor = get_object_or_404(Conductor, pk=conductor_id)
            fecha_despacho = timezone.localtime(fecha_prog).date()

            motivos_rechazo = []

            # Regla 1: Integración Mantenimiento -> Operaciones
            if unidad.estado_unidad.nombre != "OPERATIVA":
                if unidad.orden_bloqueo_id:
                    motivos_rechazo.append(
                        f"Unidad Disco {unidad.numero_disco} ({unidad.placa}) bloqueada en estado "
                        f"{unidad.estado_unidad.nombre} por Orden de Mantenimiento ORD-{unidad.orden_bloqueo_id:03d}."
                    )
                else:
                    motivos_rechazo.append(
                        f"Unidad Disco {unidad.numero_disco} ({unidad.placa}) no está OPERATIVA "
                        f"(estado actual: {unidad.estado_unidad.nombre})."
                    )

            # Regla 2: Integración RRHH -> Operaciones (Estado del conductor)
            if conductor.estado_conductor.nombre != "ACTIVO":
                motivos_rechazo.append(
                    f"Conductor {conductor.nombres} {conductor.apellidos} figura como "
                    f"{conductor.estado_conductor.nombre} en Recursos Humanos."
                )

            # Regla 3: Integración RRHH -> Operaciones (Vigencia de licencia)
            tiene_licencia_vigente = conductor.licencias.filter(
                fecha_vencimiento__gte=fecha_despacho
            ).exists()
            if not tiene_licencia_vigente:
                motivos_rechazo.append(
                    f"Conductor {conductor.nombres} {conductor.apellidos} tiene su licencia VENCIDA "
                    f"o sin registro vigente para el {fecha_despacho.strftime('%d/%m/%Y')}."
                )

            if motivos_rechazo:
                despacho = Despacho.objects.create(
                    unidad=unidad,
                    conductor=conductor,
                    ruta=ruta,
                    estado_despacho=estados_despacho["RECHAZADO"],
                    fecha_hora_programada=fecha_prog,
                    fecha_hora_salida_real=None,
                    motivo_rechazo=" | ".join(motivos_rechazo),
                    orden_relacionada=unidad.orden_bloqueo,
                )
                messages.error(
                    request,
                    f"EXCEPCIÓN — DESPACHO RECHAZADO (DESP-{despacho.id_despacho:03d}): "
                    + " | ".join(motivos_rechazo),
                )
            else:
                despacho = Despacho.objects.create(
                    unidad=unidad,
                    conductor=conductor,
                    ruta=ruta,
                    estado_despacho=estados_despacho["PROGRAMADO"],
                    fecha_hora_programada=fecha_prog,
                    fecha_hora_salida_real=None,
                )
                messages.success(
                    request,
                    f"Despacho DESP-{despacho.id_despacho:03d} PROGRAMADO con éxito: "
                    f"Ruta {ruta.codigo_ruta} | Unidad {unidad.placa} | Conductor {conductor.nombres} {conductor.apellidos}.",
                )
            return redirect("panel_operaciones")

    unidades = UnidadTransporte.objects.select_related("estado_unidad").order_by("numero_disco")
    rutas = Ruta.objects.all().order_by("codigo_ruta")
    conductores_qs = Conductor.objects.select_related("estado_conductor").prefetch_related(
        "licencias__tipo_licencia"
    ).order_by("apellidos", "nombres")

    conductores_info = []
    for cond in conductores_qs:
        ultima_licencia = cond.licencias.order_by("-fecha_vencimiento").first()
        vigente = bool(ultima_licencia and ultima_licencia.fecha_vencimiento >= hoy)
        conductores_info.append(
            {
                "conductor": cond,
                "licencia": ultima_licencia,
                "licencia_vigente": vigente,
            }
        )

    despachos = (
        Despacho.objects.select_related("unidad", "conductor", "ruta", "estado_despacho")
        .order_by("-id_despacho")
    )

    contexto = {
        "unidades": unidades,
        "rutas": rutas,
        "conductores_info": conductores_info,
        "despachos": despachos,
        "estados_conductor": EstadoConductor.objects.all(),
        "tipos_licencia": TipoLicencia.objects.all(),
        "ahora_input": timezone.localtime().strftime("%Y-%m-%dT%H:%M"),
        "hoy_input": date.today().strftime("%Y-%m-%d"),
    }
    return render(request, "operaciones/panel_operaciones.html", contexto)


def confirmar_salida(request, id_despacho):
    """Confirma la salida real en terminal y pasa un despacho PROGRAMADO a COMPLETADO."""
    if request.method == "POST":
        estados_despacho = _asegurar_catalogos_operaciones()
        despacho = get_object_or_404(
            Despacho.objects.select_related("unidad", "unidad__estado_unidad", "estado_despacho"),
            pk=id_despacho,
        )

        if despacho.estado_despacho.nombre != "PROGRAMADO":
            messages.warning(
                request,
                f"El despacho DESP-{despacho.id_despacho:03d} no está en estado PROGRAMADO.",
            )
            return redirect("panel_operaciones")

        if despacho.unidad.estado_unidad.nombre != "OPERATIVA":
            despacho.estado_despacho = estados_despacho["RECHAZADO"]
            despacho.motivo_rechazo = f"La unidad {despacho.unidad.placa} ingresó al taller antes de la salida."
            despacho.orden_relacionada = despacho.unidad.orden_bloqueo
            despacho.save()
            orden_txt = (
                f"ORD-{despacho.unidad.orden_bloqueo_id:03d}"
                if despacho.unidad.orden_bloqueo_id
                else "sin orden vinculada"
            )
            messages.error(
                request,
                f"Salida bloqueada: la unidad {despacho.unidad.placa} ingresó al taller ({orden_txt}). "
                f"DESP-{despacho.id_despacho:03d} cambió a RECHAZADO.",
            )
            return redirect("panel_operaciones")

        despacho.estado_despacho = estados_despacho["COMPLETADO"]
        despacho.fecha_hora_salida_real = timezone.now()
        despacho.save()
        messages.success(
            request,
            f"Salida confirmada en terminal: DESP-{despacho.id_despacho:03d} marcado como COMPLETADO.",
        )

    return redirect("panel_operaciones")