from django.db import models

class Categoria(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    descripcion = models.TextField(blank=True)

    def __str__(self):
        return self.nombre

class Cliente(models.Model):
    nombre = models.CharField(max_length=50)
    nif = models.CharField(max_length=20, unique=True)
    email = models.EmailField()
    telefono = models.CharField(max_length=20, blank=True)
    direccion = models.CharField(max_length=300, blank=True)
    fecha_alta = models.DateField(auto_now_add=True)
    activo = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre

class Estado(models.Model):
        
        ESTADOS = [
            ('BORRADOR', 'Borrador'),
            ('CONFIRMADO', 'Confirmado'),
            ('FACTURADO', 'Facturado'),
            ('COBRADO', 'Cobrado'),
        ]

        codigo = models.CharField(max_length=20, unique=True, choices=ESTADOS)
        descripcion = models.TextField(blank=True)

        def __str__(self):
            return self.get_codigo_display()

        class Meta:
            constraints = [
                models.CheckConstraint(
                    condition=models.Q(
                        codigo__in=[
                            'BORRADOR', 'CONFIRMADO', 'FACTURADO', 'COBRADO'
                        ]
                    ),
                    name='estado_existente'
                )
            ]
        
class Producto(models.Model):
    sku = models.CharField(max_length=30, unique=True)
    nombre = models.CharField(max_length=90)
    precio_base = models.DecimalField(max_digits=10, decimal_places=2)
    iva = models.DecimalField(max_digits=5, decimal_places=2)
    descripcion = models.TextField(blank=True)
    stock =models.PositiveIntegerField(default=0)
    activo = models.BooleanField(default=True)

    categoria = models.ForeignKey(Categoria, on_delete=models.RESTRICT, related_name='productos')

    def __str__(self):
        return self.nombre

    class Meta: 
        constraints = [
            models.CheckConstraint(
                condition=models.Q(precio_base__gte=0),
                name='precio_base_no_negativo'
                ),
            models.CheckConstraint(
                condition=models.Q(iva__gte=0, iva__lte=100),
                name='iva_producto_valido'
            )
        ]
