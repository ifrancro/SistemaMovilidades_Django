from django import forms
from .models import Ruta

class MapaInputWidget(forms.Textarea):
    # Le decimos a Django que use nuestro HTML especial en lugar del textarea normal
    template_name = 'gestion/admin_map_widget.html'

class RutaForm(forms.ModelForm):
    class Meta:
        model = Ruta
        fields = '__all__'
        widgets = {
            # Aplicamos el widget al campo 'coordenadas'
            'coordenadas': MapaInputWidget(),
        }