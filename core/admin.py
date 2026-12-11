from django.contrib import admin
from .models import Cliente, Producto, Estado, Categoria

# admin.site.register(Cliente)
@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'nif', 'email', 'telefono', 'fecha_alta', 'activo')
    search_fields = ('nombre', 'nif', 'email')
    list_filter = ('activo', 'fecha_alta')
    ordering = ('nombre',)

# admin.site.register(Categoria)
@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'descripcion')
    search_fields = ('nombre',)
    list_filter = ('nombre',)
    ordering = ('nombre',)

# admin.site.register(Producto)
@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('id', 'sku', 'nombre', 'stock', 'categoria', 'precio_base', 'iva', 'activo')
    search_fields = ('nombre', 'sku')
    list_filter = ('activo', 'categoria')
    ordering = ('nombre',)

# admin.site.register(Estado)
@admin.register(Estado)
class EstadoAdmin(admin.ModelAdmin):
    list_display = ('id', 'codigo', 'descripcion')
    search_fields = ('codigo',)
    ordering = ('id',)