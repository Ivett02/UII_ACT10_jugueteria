from django.contrib import admin
from .models import Producto

# Registrar el modelo Producto en el panel de administración
admin.site.register(Producto)
