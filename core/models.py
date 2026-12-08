from django.db import models
from django_mongodb_backend.fields import ObjectIdAutoField

class EstadoUnidad(models.Model):
    id_estado_unidad = ObjectIdAutoField(primary_key=True)
    nombre = models.CharField(max_length=20, unique=True)  # OPERATIVA, EN_TALLER

    def __str__(self):
        return self.nombre

class EstadoConductor(models.Model):
    id_estado_conductor = ObjectIdAutoField(primary_key=True)
    nombre = models.CharField(max_length=20, unique=True)  # ACTIVO, INACTIVO

    def __str__(self):
        return self.nombre

class TipoLicencia(models.Model):
    id_tipo_licencia = ObjectIdAutoField(primary_key=True)
    codigo = models.CharField(max_length=10, unique=True)  # Ej: C, D, E
    descripcion = models.CharField(max_length=100)

    def __str__(self):
        return f"Tipo {self.codigo}"

class UnidadTransporte(models.Model):
    id_unidad = ObjectIdAutoField(primary_key=True)
    placa = models.CharField(max_length=10, unique=True)
    numero_disco = models.CharField(max_length=10, unique=True)
    capacidad_pasajeros = models.PositiveIntegerField(default=40)
    kilometraje = models.PositiveIntegerField(default=0)
    estado_unidad = models.ForeignKey(EstadoUnidad, on_delete=models.PROTECT)
    orden_bloqueo = models.ForeignKey(
        "mantenimiento.OrdenMantenimiento",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="unidades_bloqueadas",)

    def __str__(self):
        return f"Disco {self.numero_disco} ({self.placa}) - {self.estado_unidad.nombre}"

class Conductor(models.Model):
    id_conductor = ObjectIdAutoField(primary_key=True)
    cedula = models.CharField(max_length=10, unique=True)
    nombres = models.CharField(max_length=60)
    apellidos = models.CharField(max_length=60)
    estado_conductor = models.ForeignKey(EstadoConductor, on_delete=models.PROTECT)

    def __str__(self):
        return f"{self.nombres} {self.apellidos} ({self.cedula})"

class Licencia(models.Model):
    id_licencia = ObjectIdAutoField(primary_key=True)
    conductor = models.ForeignKey(Conductor, on_delete=models.CASCADE, related_name="licencias")
    tipo_licencia = models.ForeignKey(TipoLicencia, on_delete=models.PROTECT)
    fecha_emision = models.DateField()
    fecha_vencimiento = models.DateField()

    def __str__(self):
        return f"{self.conductor} - {self.tipo_licencia} (Vence: {self.fecha_vencimiento})"