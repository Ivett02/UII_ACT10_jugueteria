from django.shortcuts import render, redirect
from django.urls import reverse
from .models import Producto
from .forms import ProductoForm

def index(request):
    productos = Producto.objects.all()
    return render(request, 'app_productos/index.html', {'productos': productos})

def view_producto(request, id):
    producto = Producto.objects.get(pk=id)
    # Por ahora solo redirige al index
    return redirect('index')

def add_producto(request):
    success = False

    if request.method == 'POST':
        form = ProductoForm(request.POST)
        if form.is_valid():
            form.save()
            success = True
            form = ProductoForm()  # Limpiar el formulario tras guardar
    else:
        form = ProductoForm()

    return render(request, 'app_productos/add.html', {
        'form': form,
        'success': success
    })

def edit_producto(request, id):
    producto = Producto.objects.get(pk=id)

    if request.method == 'POST':
        form = ProductoForm(request.POST, instance=producto)
        if form.is_valid():
            form.save()
            form = ProductoForm(instance=producto)
            success = True
        else:
            success = False
    else:
        form = ProductoForm(instance=producto)
        success = False

    return render(request, 'app_productos/edit.html', {
        'form': form,
        'success': success
    })

def delete_producto(request, id):
    if request.method == 'POST':
        producto = Producto.objects.get(pk=id)
        producto.delete()
    return redirect('index')
