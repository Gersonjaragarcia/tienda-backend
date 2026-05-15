from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),          # Panel de administración visual Django
    path('api/', include('api.urls')),        # Prefijo global para todos los servicios REST
]
