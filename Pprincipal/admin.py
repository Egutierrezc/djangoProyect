from django.contrib import admin

# Register your models here.
# Pprincipal/admin.py

from django.contrib import admin
from .models import Categoria, Producto

# Configuración para el modelo Categoria
@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'slug') # Muestra estas columnas en el listado
    prepopulated_fields = {'slug': ('nombre',)} # Autocompleta el slug al escribir el nombre
    search_fields = ('nombre',)

# Configuración para el modelo Producto
@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'categoria', 'precio', 'stock', 'disponible', 'creado_en', 'actualizado_en')
    list_filter = ('disponible', 'categoria', 'creado_en') # Permite filtrar
    list_editable = ('precio', 'stock', 'disponible') # Permite editar directamente desde el listado
    search_fields = ('nombre', 'descripcion')
    prepopulated_fields = {'slug': ('nombre',)}
    date_hierarchy = 'creado_en' # Muestra navegación por fecha