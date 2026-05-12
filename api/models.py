from django.db import models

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

