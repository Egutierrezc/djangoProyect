from django.db import models



from django.db import models

# Modelo para las categorías de productos
class Categoria(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True) # Para URLs amigables

    class Meta:
        verbose_name = 'Categoría'
        verbose_name_plural = 'Categorías'
        ordering = ['nombre']

    def __str__(self):
        return self.nombre
    
    # Método opcional para obtener la URL de la categoría
    def get_url(self):
        # Asegúrate de tener una URL definida con el nombre 'productos_por_categoria'
        from django.urls import reverse
        return reverse('productos_por_categoria', args=[self.slug])

# Modelo para los productos
class Producto(models.Model):
    # Requerimientos obligatorios
    nombre = models.CharField(max_length=200, unique=True)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField(default=0)
    descripcion = models.TextField(blank=True)
    # Requerimiento de imagen: requiere que instales Pillow (pip install Pillow)
    imagen = models.ImageField(upload_to='productos/', blank=True, null=True)
    
    # Atributos adicionales (para la estructura de navegación y gestión)
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE)
    disponible = models.BooleanField(default=True)
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)
    slug = models.SlugField(max_length=200, unique=True) # Para URLs amigables
    
    class Meta:
        verbose_name = 'Producto'
        verbose_name_plural = 'Productos'
        ordering = ['nombre']

    def __str__(self):
        return self.nombre
    
    # Método para obtener la URL del detalle del producto
    def get_url(self):
        # Asegúrate de tener una URL definida con el nombre 'detalle_producto'
        from django.urls import reverse
        return reverse('detalle_producto', args=[self.categoria.slug, self.slug])