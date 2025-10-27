from django import forms
from .models import Pelicula

class PeliculaForm(forms.ModelForm):
    class Meta:
        model = Pelicula
        fields = ['titulo', 'genero', 'duracion', 'clasificacion', 'sinopsis', 'imagen_pelicula']
        widgets = {
            'sinopsis': forms.Textarea(attrs={'rows': 4}),
        }