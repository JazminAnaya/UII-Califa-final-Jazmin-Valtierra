from django.db import models

class Pelicula(models.Model):
    CLASIFICACION_CHOICES = [
        ('A', 'A - Para todo público'),
        ('B', 'B - Para adolescentes'),
        ('B15', 'B15 - Mayores de 15 años'),
        ('C', 'C - Mayores de 18 años'),
        ('D', 'D - Películas para adultos'),
    ]
    
    id_pelicula = models.AutoField(primary_key=True)
    titulo = models.CharField(max_length=200, help_text="Título de la película")
    genero = models.CharField(max_length=100)
    duracion = models.CharField(max_length=20, help_text="Duración en minutos")
    clasificacion = models.CharField(max_length=3, choices=CLASIFICACION_CHOICES)
    sinopsis = models.TextField(help_text="Sinopsis de la película")
    imagen_pelicula = models.ImageField(upload_to='img_peliculas/', blank=True, null=True)

    def __str__(self):
        return self.titulo

    class Meta:
        verbose_name = "Película"
        verbose_name_plural = "Películas"

class Funcion(models.Model):
    IDIOMA_CHOICES = [
        ('español', 'Español'),
        ('ingles', 'Inglés'),
        ('subtitulada', 'Subtitulada'),
    ]
    
    id_funcion = models.AutoField(primary_key=True)
    id_pelicula = models.ForeignKey(Pelicula, on_delete=models.CASCADE, related_name='funciones')
    id_sala = models.IntegerField()
    id_sucursal = models.IntegerField()
    fecha_hora = models.DateTimeField()
    precio_boleto = models.DecimalField(max_digits=6, decimal_places=2)
    idioma = models.CharField(max_length=20, choices=IDIOMA_CHOICES)

    def __str__(self):
        return f"{self.id_pelicula.titulo} - {self.fecha_hora}"

    class Meta:
        verbose_name = "Función"
        verbose_name_plural = "Funciones"