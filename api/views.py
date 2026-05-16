from rest_framework import viewsets
from rest_framework.response import Response
from .models import Producto
from .serializers import ProductoSerializer
from rest_framework.generics import CreateAPIView
from .models import Contacto
from .serializers import ContactoSerializer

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
    
class ContactoCreateView(CreateAPIView):
    """
    Endpoint público para recibir y almacenar el formulario de contacto.
    """
    
    queryset = Contacto.objects.all()
    serializer_class = ContactoSerializer

    def perform_create(self, serializer):
        # Si el usuario ya está autenticado en la plataforma, vincula su cuenta al registro
        if self.request.user.is_authenticated:
            serializer.save(usuario=self.request.user)
        else:
            serializer.save()
    # Especificamos el conjunto de datos base donde operará la vista
    queryset = Contacto.objects.all()
    
    # Vinculamos el serializador encargado de validar los datos entrantes (nombre, correo, mensaje)
    serializer_class = ContactoSerializer

