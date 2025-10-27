from django.urls import path
from . import views

app_name = 'app_pelicula_funcion'

urlpatterns = [
    path('', views.listar_peliculas, name='listar_peliculas'),
    path('pelicula/<int:pelicula_id>/', views.detalle_pelicula, name='detalle_pelicula'),
    path('crear/', views.crear_pelicula, name='crear_pelicula'),
    path('editar/<int:pelicula_id>/', views.editar_pelicula, name='editar_pelicula'),
    path('borrar/<int:pelicula_id>/', views.borrar_pelicula, name='borrar_pelicula'),
]