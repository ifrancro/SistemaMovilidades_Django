from django.shortcuts import render
from .models import Ruta  # <--- ¿Importaste el modelo?

def mapa_view(request):
    # Traemos todas las rutas
    rutas = Ruta.objects.all()
    
    # Empaquetamos los datos
    context = {
        'rutas': rutas  # <--- ¿Estás enviando esto?
    }
    
    return render(request, 'gestion/mapa.html', context)