from django.contrib import admin
from .models import Pedido, LineaPedido

class LineaPedidoInline(admin.TabularInline):
    model = LineaPedido
    extra = 1

# admin.site.register(Pedido)
@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = ('id', 'cliente', 'fecha', 'estado', 'total', 'observaciones')
    search_fields = ('cliente__nombre', 'cliente__nif', 'producto__nombre', 'producto__sku')
    list_filter = ('estado', 'fecha')
    ordering = ('-fecha',)
    inlines = [LineaPedidoInline]

# admin.site.register(LineaPedido)
@admin.register(LineaPedido)
class LineaPedidoAdmin(admin.ModelAdmin):
    list_display = ('id', 'pedido', 'producto', 'cantidad', 'precio_aplicado'
                    , 'iva_aplicado', 'descuento')
    search_fields = ('producto__nombre', 'producto__sku')
    list_filter = ('producto__categoria',)
    ordering = ('pedido',)

