import math

from django.db.models import Avg
from django.shortcuts import render

from core.models import UnidadTransporte
from operaciones.models import Ruta

MINUTOS_HORA = 60
SALIDAS_POR_BUS_HORA = 1  # supuesto fijo: cada bus adicional aporta 1 salida en la hora pico
CAPACIDAD_POR_DEFECTO = 40


def _entero(texto, defecto, minimo=0):
    """Convierte texto a entero; si está vacío o es inválido usa el valor real."""
    try:
        return max(minimo, int(str(texto).strip()))
    except (TypeError, ValueError):
        return defecto


def _cobertura(capacidad, demanda):
    if demanda <= 0:
        return 100.0
    return round(min(100.0, capacidad / demanda * 100), 1)


def simulador_dss(request):
    """Simulador DSS: compara 2 alternativas para cubrir la hora pico y permite variar supuestos."""
    rutas = list(Ruta.objects.order_by("-demanda_hora_pico", "codigo_ruta"))
    operativas_qs = UnidadTransporte.objects.filter(estado_unidad__nombre="OPERATIVA")
    operativas = operativas_qs.count()
    promedio = operativas_qs.aggregate(p=Avg("capacidad_pasajeros"))["p"]
    capacidad_bus = int(round(promedio)) if promedio else CAPACIDAD_POR_DEFECTO

    contexto = {"rutas": rutas, "operativas": operativas, "capacidad_bus": capacidad_bus}
    if not rutas:
        return render(request, "core/simulador_dss.html", contexto)

    # --- Datos reales + supuestos variables ---
    ruta_id = _entero(request.GET.get("ruta"), rutas[0].id_ruta)
    ruta = next((r for r in rutas if r.id_ruta == ruta_id), rutas[0])

    demanda_txt = request.GET.get("demanda", "").strip()
    reserva_txt = request.GET.get("reserva", "").strip()
    demanda = _entero(demanda_txt, ruta.demanda_hora_pico)
    reserva = _entero(reserva_txt, operativas)
    intervalo_min = _entero(request.GET.get("intervalo_min"), 4, minimo=1)

    # --- Situación actual de la ruta ---
    frecuencia = max(1, ruta.frecuencia_minutos)
    salidas_actuales = MINUTOS_HORA / frecuencia
    capacidad_actual = salidas_actuales * capacidad_bus
    deficit = max(0.0, demanda - capacidad_actual)
    por_bus = capacidad_bus * SALIDAS_POR_BUS_HORA
    buses_necesarios = math.ceil(deficit / por_bus) if deficit > 0 else 0

    # --- Alternativa A: reasignar buses desde rutas con excedente real ---
    otras = []
    liberables_total = 0
    for otra in rutas:
        if otra.id_ruta == ruta.id_ruta:
            continue
        cap_otra = MINUTOS_HORA / max(1, otra.frecuencia_minutos) * capacidad_bus
        excedente = cap_otra - otra.demanda_hora_pico
        liberables = max(0, int(excedente // por_bus))
        liberables_total += liberables
        otras.append({
            "ruta": otra,
            "capacidad": round(cap_otra),
            "excedente": round(excedente),
            "liberables": liberables,
        })
    reasignados = min(buses_necesarios, liberables_total)
    cap_a = capacidad_actual + reasignados * por_bus
    alt_a = {
        "buses": reasignados,
        "capacidad": round(cap_a),
        "cobertura": _cobertura(cap_a, demanda),
        "cubre": cap_a >= demanda,
    }

    # --- Alternativa B: acortar intervalo usando buses en reserva ---
    max_extra_intervalo = max(0, int(MINUTOS_HORA / intervalo_min - salidas_actuales))
    extra_b = min(buses_necesarios, reserva, max_extra_intervalo)
    salidas_b = salidas_actuales + extra_b * SALIDAS_POR_BUS_HORA
    cap_b = salidas_b * capacidad_bus
    alt_b = {
        "buses": extra_b,
        "intervalo": round(MINUTOS_HORA / salidas_b, 1),
        "capacidad": round(cap_b),
        "cobertura": _cobertura(cap_b, demanda),
        "cubre": cap_b >= demanda,
    }

    # --- Recomendación ---
    if deficit == 0:
        elegida = None
        recomendacion = {
            "nivel": "success",
            "texto": f"No se requiere acción: la capacidad actual de {ruta.codigo_ruta} cubre la demanda pico.",
        }
    else:
        if alt_a["cubre"] != alt_b["cubre"]:
            elegida = "A" if alt_a["cubre"] else "B"
        else:
            elegida = "B" if alt_b["cobertura"] >= alt_a["cobertura"] else "A"
        datos = alt_a if elegida == "A" else alt_b
        if datos["cubre"]:
            recomendacion = {
                "nivel": "success",
                "texto": f"Se recomienda la Alternativa {elegida}: cubre el 100% de la demanda pico de {ruta.codigo_ruta}.",
            }
        else:
            recomendacion = {
                "nivel": "danger",
                "texto": (
                    f"Ninguna alternativa cubre toda la demanda. La mejor es la Alternativa {elegida} "
                    f"({datos['cobertura']}%): se requiere reforzar la flota o liberar unidades en taller."
                ),
            }

    contexto.update({
        "ruta": ruta,
        "demanda": demanda,
        "demanda_real": ruta.demanda_hora_pico,
        "demanda_txt": demanda_txt,
        "demanda_modificada": demanda != ruta.demanda_hora_pico,
        "reserva": reserva,
        "reserva_txt": reserva_txt,
        "reserva_modificada": reserva != operativas,
        "intervalo_min": intervalo_min,
        "frecuencia": frecuencia,
        "salidas_actuales": salidas_actuales,
        "capacidad_actual": round(capacidad_actual),
        "deficit": round(deficit),
        "buses_necesarios": buses_necesarios,
        "liberables_total": liberables_total,
        "otras": otras,
        "alt_a": alt_a,
        "alt_b": alt_b,
        "elegida": elegida,
        "recomendacion": recomendacion,
    })
    return render(request, "core/simulador_dss.html", contexto)