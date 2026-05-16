from django.db import models
from django.conf import settings
class Producto(models.Model):
    # Opciones para el campo categoría
    CATEGORIAS = [
        ('mueble', 'Mueble'),
        ('artesania', 'Artesanía'),
    ]

    nombre = models.CharField(max_length=150, verbose_name="Nombre del Producto")
    descripcion = models.TextField(blank=True, null=True, verbose_name="Descripción")
    precio = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="Precio")
    categoria = models.CharField(max_length=20, choices=CATEGORIAS, default='mueble')
    imagen_url = models.URLField(max_length=500, blank=True, null=True)
    stock = models.IntegerField(default=0)
    esta_disponible = models.BooleanField(default=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nombre} - ${self.precio}"

    class Meta:
        verbose_name = "Producto"
        verbose_name_plural = "Productos"

class Contacto(models.Model):
    # Relación opcional con el usuario registrado en el sistema (permite nulos si es un usuario anónimo)
    usuario = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, blank=True, null=True, related_name='mensajes_contacto')

    # Campo de texto para el nombre del remitente con un límite de 100 caracteres
    nombre = models.CharField(max_length=100)
    
    # Campo validado automáticamente por Django para asegurar una estructura de correo electrónico válida
    correo = models.EmailField()
    
    # Campo de texto corto opcional para identificar el motivo del mensaje
    asunto = models.CharField(max_length=150, blank=True, null=True)
    
    # Campo de texto largo y libre para almacenar el mensaje completo enviado por el usuario
    mensaje = models.TextField()
    
    # Registra de forma automática el día y la hora exacta en que se recibe el formulario
    fecha_envio = models.DateTimeField(auto_now_add=True)

    # Método para representar el registro con un texto descriptivo en el panel de administración
    def __str__(self):
        return f"Mensaje de {self.nombre} - {self.correo} (Usuario: {self.usuario})"