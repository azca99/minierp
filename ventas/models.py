from django.db import models
from core.models import Cliente, Producto, Estado

class Pedido(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.RESTRICT, related_name='pedidos')
    estado = models.ForeignKey(Estado, on_delete=models.RESTRICT, related_name='pedidos')
    fecha = models.DateField(auto_now_add=True)
    total = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    observaciones = models.TextField(blank=True)

    def __str__(self):
        return f"Pedido {self.id} - Cliente: {self.cliente.nombre}"

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=models.Q(total__gte=0),
                name='total_no_negativo'
            )
        ]

class LineaPedido(models.Model):
    pedido = models.ForeignKey(Pedido, on_delete=models.CASCADE, related_name='lineas')
    producto = models.ForeignKey(Producto, on_delete=models.RESTRICT, related_name='lineas_pedido')
    cantidad = models.PositiveIntegerField()
    precio_aplicado = models.DecimalField(max_digits=10, decimal_places=2)
    iva_aplicado = models.DecimalField(max_digits=5, decimal_places=2)
    descuento = models.DecimalField(max_digits=5, decimal_places=2, default=0.00)

    def __str__(self):
        return f"Producto: {self.producto.nombre} - Cantidad: {self.cantidad}"

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=models.Q(cantidad__gt=0),
                name='cantidad_positiva'
            ),
            models.CheckConstraint(
                condition=models.Q(precio_aplicado__gte=0),
                name='precio_aplicado_no_negativo'
            ),
            models.CheckConstraint(
                condition=models.Q(iva_aplicado__gte=0, iva_aplicado__lte=100),
                name='iva_aplicado_valido'
            ),
            models.CheckConstraint(
                condition=models.Q(descuento__gte=0, descuento__lte=100),
                name='descuento_valido'
            )
        ]