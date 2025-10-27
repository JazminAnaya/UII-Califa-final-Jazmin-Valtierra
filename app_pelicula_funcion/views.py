from django.shortcuts import render, get_object_or_404, redirect
from .models import Pelicula
from .forms import PeliculaForm

def listar_peliculas(request):
    peliculas = Pelicula.objects.all()
    return render(request, 'listar_peliculas.html', {'peliculas': peliculas})

def detalle_pelicula(request, pelicula_id):
    pelicula = get_object_or_404(Pelicula, id_pelicula=pelicula_id)
    return render(request, 'detalle_pelicula.html', {'pelicula': pelicula})

def crear_pelicula(request):
    if request.method == 'POST':
        form = PeliculaForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('app_pelicula_funcion:listar_peliculas')
    else:
        form = PeliculaForm()
    return render(request, 'formulario_pelicula.html', {'form': form, 'titulo': 'Crear Película'})

def editar_pelicula(request, pelicula_id):
    pelicula = get_object_or_404(Pelicula, id_pelicula=pelicula_id)
    if request.method == 'POST':
        form = PeliculaForm(request.POST, request.FILES, instance=pelicula)
        if form.is_valid():
            form.save()
            return redirect('app_pelicula_funcion:detalle_pelicula', pelicula_id=pelicula.id_pelicula)
    else:
        form = PeliculaForm(instance=pelicula)
    return render(request, 'formulario_pelicula.html', {'form': form, 'titulo': 'Editar Película'})

def borrar_pelicula(request, pelicula_id):
    pelicula = get_object_or_404(Pelicula, id_pelicula=pelicula_id)
    if request.method == 'POST':
        pelicula.delete()
        return redirect('app_pelicula_funcion:listar_peliculas')
    return render(request, 'confirmar_borrar.html', {'pelicula': pelicula})