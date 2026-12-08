from django.db import models
from django_mongodb_backend.fields import ObjectIdAutoField
from core.models import UnidadTransporte

class TipoMantenimiento(models.Model):
    id_tipo_mantenimiento = ObjectIdAutoField(primary_key=True)
    nombre = models.CharField(max_length=20, unique=True)  # PREVENTIVO, CORRECTIVO
    descripcion = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre

class EstadoOrden(models.Model):
    id_estado_orden = ObjectIdAutoField(primary_key=True)
    nombre = models.CharField(max_length=20, unique=True)  # ABIERTA, CERRADA

    def __str__(self):
        return self.nombre

class OrdenMantenimiento(models.Model):
    id_orden = ObjectIdAutoField(primary_key=True)
    numero = models.PositiveIntegerField(unique=True, default=0, editable=False)
    unidad = models.ForeignKey(UnidadTransporte, on_delete=models.PROTECT, related_name="ordenes")
    tipo_mantenimiento = models.ForeignKey(TipoMantenimiento, on_delete=models.PROTECT)
    estado_orden = models.ForeignKey(EstadoOrden, on_delete=models.PROTECT)
    descripcion_falla = models.TextField()
    fecha_ingreso = models.DateField(auto_now_add=True)
    fecha_cierre = models.DateField(null=True, blank=True)

    @property
    def codigo(self):
        """Código legible de la orden (ORD-001), ya que el ID en MongoDB es un ObjectId."""
        return f"ORD-{self.numero:03d}"

    def save(self, *args, **kwargs):
        if not self.numero:
            ultimo = OrdenMantenimiento.objects.order_by("-numero").values_list("numero", flat=True).first()
            self.numero = (ultimo or 0) + 1
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.codigo} | {self.unidad.placa} ({self.estado_orden.nombre})"