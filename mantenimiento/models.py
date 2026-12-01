from django.db import models
from core.models import UnidadTransporte

class TipoMantenimiento(models.Model):
    id_tipo_mantenimiento = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=20, unique=True)  # PREVENTIVO, CORRECTIVO
    descripcion = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre

class EstadoOrden(models.Model):
    id_estado_orden = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=20, unique=True)  # ABIERTA, CERRADA

    def __str__(self):
        return self.nombre

class OrdenMantenimiento(models.Model):
    id_orden = models.AutoField(primary_key=True)
    unidad = models.ForeignKey(UnidadTransporte, on_delete=models.PROTECT, related_name="ordenes")
    tipo_mantenimiento = models.ForeignKey(TipoMantenimiento, on_delete=models.PROTECT)
    estado_orden = models.ForeignKey(EstadoOrden, on_delete=models.PROTECT)
    descripcion_falla = models.TextField()
    fecha_ingreso = models.DateField(auto_now_add=True)
    fecha_cierre = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"ORD-{self.id_orden:03d} | {self.unidad.placa} ({self.estado_orden.nombre})"