# Pprincipal/urls.py

from django.urls import path
from . import views

urlpatterns = [
    # 1. RUTA DE REGISTRO
    path('register/', views.register_user, name='register'),
    
    # 2. PÁGINA PRINCIPAL (Muestra Login o Tienda)
    path('', views.home, name='home'),
    
    # 3. PÁGINA POR CATEGORÍA
    path('<slug:categoria_slug>/', views.productos_por_categoria, name='productos_por_categoria'),
    
    # 4. PÁGINA DE DETALLE DEL PRODUCTO
    path('<slug:categoria_slug>/<slug:producto_slug>/', views.detalle_producto, name='detalle_producto'),

    # 5. RUTA DEL CARRITO (Añadida para solucionar el NoReverseMatch)
    # NOTA: Esta URL llama a la vista 'add_to_cart' y usa el nombre 'add_to_cart'
    path('carrito/add/<slug:producto_slug>/', views.add_to_cart, name='add_to_cart'),
]