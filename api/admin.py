from django.contrib import admin
from .models import Producto

@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'precio', 'categoria', 'stock', 'esta_disponible')
    list_filter = ('categoria', 'esta_disponible')
    search_fields = ('nombre',)
