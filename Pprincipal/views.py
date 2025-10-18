# Pprincipal/views.py

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth import login as auth_login
from django.contrib import messages
from .models import Categoria, Producto

# --- 1. VISTA PRINCIPAL Y DE NAVEGACIÓN ---

def home(request, categoria_slug=None):
    categorias = Categoria.objects.all()

    # Manejar el Login si el usuario no está autenticado
    if not request.user.is_authenticated:
        if request.method == 'POST':
            login_form = AuthenticationForm(request, data=request.POST)
            if login_form.is_valid():
                user = login_form.get_user()
                auth_login(request, user)
                return redirect('home')
        else:
            login_form = AuthenticationForm()
            
        context = {
            'categorias': categorias,
            'login_form': login_form,
        }
        return render(request, 'Pprincipal/login_home.html', context)
        
    # Lógica de la Tienda (si el usuario está autenticado)
    if categoria_slug:
        categoria = get_object_or_404(Categoria, slug=categoria_slug)
        productos = Producto.objects.filter(categoria=categoria, disponible=True)
        titulo = f'Productos en {categoria.nombre}'
        categoria_actual = categoria
    else:
        productos = Producto.objects.filter(disponible=True)
        titulo = 'Todos los Productos'
        categoria_actual = None

    context = {
        'productos': productos,
        'categorias': categorias,
        'categoria_actual': categoria_actual,
        'titulo': titulo,
    }
    return render(request, 'Pprincipal/tienda_principal.html', context) 

# La vista productos_por_categoria ahora se gestiona directamente en la URL
def productos_por_categoria(request, categoria_slug):
    return home(request, categoria_slug=categoria_slug)


# --- 2. VISTAS DE AUTENTICACIÓN ---

def register_user(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            auth_login(request, user)
            return redirect('home') 
    else:
        form = UserCreationForm()
        
    context = {
        'register_form': form,
        'categorias': Categoria.objects.all() 
    }
    return render(request, 'Pprincipal/register.html', context)


# --- 3. VISTA DE DETALLE DE PRODUCTO ---

def detalle_producto(request, categoria_slug, producto_slug):
    producto = get_object_or_404(
        Producto,
        categoria__slug=categoria_slug, 
        slug=producto_slug,           
        disponible=True
    )
    
    context = {
        'producto': producto,
        'categorias': Categoria.objects.all(),
    }
    return render(request, 'Pprincipal/detalle_producto.html', context)


# --- 4. VISTA DE CARRITO ---

def add_to_cart(request, producto_slug):
    """Maneja la acción de añadir un producto al carrito (sesión)."""
    if request.method == 'POST':
        producto = get_object_or_404(Producto, slug=producto_slug)
        
        try:
            cantidad = int(request.POST.get('cantidad', 1))
            if cantidad < 1:
                cantidad = 1
        except (TypeError, ValueError):
            cantidad = 1

        # Verificación de Stock
        if cantidad > producto.stock:
            messages.error(request, f"Solo quedan {producto.stock} unidades de {producto.nombre} en stock.")
            return redirect('detalle_producto', categoria_slug=producto.categoria.slug, producto_slug=producto.slug)

        # Lógica del Carrito (Usando Sesiones)
        cart = request.session.get('cart', {})
        
        # El producto_slug es la clave. La cantidad se suma a lo que ya había.
        cart_key = producto.slug
        cart[cart_key] = cart.get(cart_key, 0) + cantidad
        
        # Guarda el carrito actualizado en la sesión
        request.session['cart'] = cart
        request.session.modified = True
        
        messages.success(request, f"¡{cantidad}x {producto.nombre} añadido al carrito!")

        return redirect('detalle_producto', categoria_slug=producto.categoria.slug, producto_slug=producto.slug)
    
    return redirect('home')