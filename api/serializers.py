from rest_framework import serializers
from .models import Contacto
from .models import Producto

class ProductoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Producto
        fields = '__all__' # Esto incluye ID, nombre, precio, imagen, etc.

class ContactoSerializer(serializers.ModelSerializer):
    class Meta:
        # Indicamos a Django REST Framework que este serializador pertenece al modelo Contacto
        model = Contacto
        
        # Mapeamos todos los campos para permitir que el frontend envíe y valide la información completa
        fields = '__all__'