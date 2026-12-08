from django.db import models
from django_mongodb_backend.fields import ObjectIdAutoField
from core.models import UnidadTransporte, Conductor

class EstadoDespacho(models.Model):
    id_estado_despacho = ObjectIdAutoField(primary_key=True)
    nombre = models.CharField(max_length=20, unique=True)  # PROGRAMADO, COMPLETADO, RECHAZADO

    def __str__(self):
        return self.nombre

class Ruta(models.Model):
    id_ruta = ObjectIdAutoField(primary_key=True)
    codigo_ruta = models.CharField(max_length=10, unique=True)
    nombre_ruta = models.CharField(max_length=100)
    frecuencia_minutos = models.PositiveIntegerField(default=10)
    demanda_hora_pico = models.PositiveIntegerField(default=200)

    def __str__(self):
        return f"{self.codigo_ruta} - {self.nombre_ruta}"

class Parada(models.Model):
    id_parada = ObjectIdAutoField(primary_key=True)
    nombre = models.CharField(max_length=100, unique=True)
    sector = models.CharField(max_length=50)
    latitud = models.DecimalField(max_digits=9, decimal_places=6, default=-0.180653)
    longitud = models.DecimalField(max_digits=9, decimal_places=6, default=-78.467834)

    def __str__(self):
        return f"{self.nombre} ({self.sector})"

class RutaParada(models.Model):
    id_ruta_parada = ObjectIdAutoField(primary_key=True)
    ruta = models.ForeignKey(Ruta, on_delete=models.CASCADE, related_name="paradas")
    parada = models.ForeignKey(Parada, on_delete=models.PROTECT)
    orden_secuencia = models.PositiveIntegerField()
    minutos_desde_origen = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["orden_secuencia"]
        unique_together = ("ruta", "orden_secuencia")

    def __str__(self):
        return f"{self.ruta.codigo_ruta} - #{self.orden_secuencia} {self.parada.nombre}"

class Despacho(models.Model):
    id_despacho = ObjectIdAutoField(primary_key=True)
    numero = models.PositiveIntegerField(unique=True, default=0, editable=False)
    unidad = models.ForeignKey(UnidadTransporte, on_delete=models.PROTECT)
    conductor = models.ForeignKey(Conductor, on_delete=models.PROTECT)
    ruta = models.ForeignKey(Ruta, on_delete=models.PROTECT)
    estado_despacho = models.ForeignKey(EstadoDespacho, on_delete=models.PROTECT)
    fecha_hora_programada = models.DateTimeField()
    fecha_hora_salida_real = models.DateTimeField(null=True, blank=True)

    motivo_rechazo = models.TextField(blank=True, default="")
    orden_relacionada = models.ForeignKey(
        "mantenimiento.OrdenMantenimiento",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="despachos_rechazados",
    )

    @property
    def codigo(self):
        """Código legible del despacho (DESP-001), ya que el ID en MongoDB es un ObjectId."""
        return f"DESP-{self.numero:03d}"

    def save(self, *args, **kwargs):
        if not self.numero:
            ultimo = Despacho.objects.order_by("-numero").values_list("numero", flat=True).first()
            self.numero = (ultimo or 0) + 1
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.codigo} | {self.ruta.codigo_ruta} - {self.unidad.placa} ({self.estado_despacho.nombre})"