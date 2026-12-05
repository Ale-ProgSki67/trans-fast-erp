from datetime import date

from django.core.management.base import BaseCommand

from core.models import (
    Conductor, EstadoConductor, EstadoUnidad, Licencia, TipoLicencia, UnidadTransporte,
)
from mantenimiento.models import EstadoOrden, OrdenMantenimiento, TipoMantenimiento
from operaciones.models import EstadoDespacho, Ruta


class Command(BaseCommand):
    help = "Carga catálogos y datos de prueba (caso válido y excepción) para Trans Fast.Inc"

    def handle(self, *args, **options):
        # ---------- 1. CATÁLOGOS ----------
        operativa, _ = EstadoUnidad.objects.get_or_create(nombre="OPERATIVA")
        en_taller, _ = EstadoUnidad.objects.get_or_create(nombre="EN_TALLER")

        activo, _ = EstadoConductor.objects.get_or_create(nombre="ACTIVO")
        inactivo, _ = EstadoConductor.objects.get_or_create(nombre="INACTIVO")

        tipos_lic = {}
        for codigo, desc in [
            ("C", "Licencia profesional tipo C"),
            ("D", "Licencia profesional tipo D (Transporte de pasajeros)"),
            ("E", "Licencia profesional tipo E (Vehículos pesados)"),
        ]:
            tipos_lic[codigo], _ = TipoLicencia.objects.get_or_create(
                codigo=codigo, defaults={"descripcion": desc}
            )

        TipoMantenimiento.objects.get_or_create(
            nombre="PREVENTIVO", defaults={"descripcion": "Mantenimiento programado por kilometraje"}
        )
        correctivo, _ = TipoMantenimiento.objects.get_or_create(
            nombre="CORRECTIVO", defaults={"descripcion": "Reparación por falla reportada"}
        )

        abierta, _ = EstadoOrden.objects.get_or_create(nombre="ABIERTA")
        EstadoOrden.objects.get_or_create(nombre="CERRADA")

        for nombre in ("PROGRAMADO", "COMPLETADO", "RECHAZADO"):
            EstadoDespacho.objects.get_or_create(nombre=nombre)

        self.stdout.write(self.style.SUCCESS("Catálogos cargados."))

        # ---------- 2. UNIDADES (BUSES) ----------
        unidades = {}
        for disco, placa, capacidad, km in [
            ("101", "PBA-1011", 40, 85000),
            ("102", "PBA-1022", 40, 120000),
            ("103", "PBA-1033", 45, 60000),
            ("104", "PBA-1044", 40, 150000),
        ]:
            unidades[disco], _ = UnidadTransporte.objects.get_or_create(
                placa=placa,
                defaults={
                    "numero_disco": disco,
                    "capacidad_pasajeros": capacidad,
                    "kilometraje": km,
                    "estado_unidad": operativa,
                },
            )

        # BUS 104 entra al taller con una orden ABIERTA (genera el bloqueo)
        bus_104 = unidades["104"]
        orden = OrdenMantenimiento.objects.filter(unidad=bus_104, estado_orden=abierta).first()
        if orden is None:
            orden = OrdenMantenimiento.objects.create(
                unidad=bus_104,
                tipo_mantenimiento=correctivo,
                estado_orden=abierta,
                descripcion_falla="Falla en el sistema de frenos reportada en ruta",
            )
        bus_104.estado_unidad = en_taller
        bus_104.orden_bloqueo_id = orden.id_orden
        bus_104.save()

        self.stdout.write(self.style.SUCCESS(
            f"Unidades cargadas. Disco 104 bloqueado por ORD-{orden.id_orden:03d}."
        ))

        # ---------- 3. CONDUCTORES Y LICENCIAS (RRHH) ----------
        conductores = [
            # cedula, nombres, apellidos, estado, tipo, emision, vencimiento
            ("1712345678", "Juan", "Pérez", activo, "D", date(2024, 1, 15), date(2029, 1, 15)),   # VÁLIDO
            ("1723456789", "Carlos", "Andrade", activo, "D", date(2023, 3, 10), date(2028, 3, 10)),  # VÁLIDO
            ("1734567890", "María", "López", activo, "D", date(2021, 6, 30), date(2026, 6, 30)),   # LICENCIA VENCIDA
            ("1745678901", "Pedro", "Guamán", inactivo, "E", date(2024, 5, 1), date(2029, 5, 1)),   # INACTIVO
        ]
        for cedula, nombres, apellidos, estado, tipo, emision, vence in conductores:
            conductor, creado = Conductor.objects.get_or_create(
                cedula=cedula,
                defaults={"nombres": nombres, "apellidos": apellidos, "estado_conductor": estado},
            )
            if creado:
                Licencia.objects.create(
                    conductor=conductor,
                    tipo_licencia=tipos_lic[tipo],
                    fecha_emision=emision,
                    fecha_vencimiento=vence,
                )

        self.stdout.write(self.style.SUCCESS("Conductores y licencias cargados."))

        # ---------- 4. RUTAS ----------
        for codigo, nombre, frecuencia, demanda in [
            ("R-01", "Carcelén - Quitumbe", 8, 350),
            ("R-02", "La Ofelia - Marín", 12, 180),
            ("R-03", "Calderón - El Ejido", 15, 120),
        ]:
            Ruta.objects.get_or_create(
                codigo_ruta=codigo,
                defaults={
                    "nombre_ruta": nombre,
                    "frecuencia_minutos": frecuencia,
                    "demanda_hora_pico": demanda,
                },
            )

        self.stdout.write(self.style.SUCCESS("Rutas cargadas. Datos de prueba listos."))