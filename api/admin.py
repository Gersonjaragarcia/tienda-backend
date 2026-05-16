from django.contrib import admin
from .models import Producto
from .models import Contacto

@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'precio', 'categoria', 'stock', 'esta_disponible')
    list_filter = ('categoria', 'esta_disponible')
    search_fields = ('nombre',)
    
@admin.register(Contacto)
class ContactoAdmin(admin.ModelAdmin):
    # Añadimos 'usuario' a la lista de columnas visibles
    list_display = ('nombre', 'usuario', 'correo', 'asunto', 'fecha_envio')
    
    # Permitimos filtrar los mensajes por fecha y por si pertenecen a un usuario registrado
    list_filter = ('fecha_envio', 'usuario')
    
    # Habilitamos la búsqueda por nombre, correo, mensaje y por el nombre de usuario de Django
    search_fields = ('nombre', 'correo', 'mensaje', 'usuario__username')
