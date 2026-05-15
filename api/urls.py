from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProductoViewSet

# El Router genera automáticamente los endpoints: /api/productos/ y /api/productos/<id>/
router = DefaultRouter()
router.register(r'productos', ProductoViewSet, basename='producto')

urlpatterns = [
    path('', include(router.urls)),
]
