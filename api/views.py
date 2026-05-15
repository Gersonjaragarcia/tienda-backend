from rest_framework import viewsets
from rest_framework.response import Response
from .models import Producto
from .serializers import ProductoSerializer

class ProductoViewSet(viewsets.ModelViewSet):
    """
    Controlador de la API para gestionar el catálogo de Hogar & Arte.
    Proporciona de forma automática las operaciones CRUD en formato JSON.
    """
    queryset = Producto.objects.all().order_by('-fecha_creacion')
    serializer_class = ProductoSerializer

    # Lógica opcional para filtrar por categoría (muebles o artesanías) mediante URL
    def get_queryset(self):
        queryset = Producto.objects.all().order_by('-fecha_creacion')
        categoria = self.request.query_params.get('categoria', None)
        if categoria is not None:
            queryset = queryset.filter(categoria=categoria)
        return queryset

