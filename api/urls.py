from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProductoViewSet, ContactoCreateView

# El Router genera automáticamente los endpoints: /api/productos/ y /api/productos/<id>/
router = DefaultRouter()
router.register(r'productos', ProductoViewSet, basename='producto')

urlpatterns = [
    path('', include(router.urls)),
    
    # Creamos la ruta '/api/contacto/' mapeada directamente a nuestra vista de creación de datos
    path('contacto/', ContactoCreateView.as_view(), name='contacto-create'),
]
