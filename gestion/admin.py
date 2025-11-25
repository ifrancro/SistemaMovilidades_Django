from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Usuario, Ruta, Vehiculo, Queja
from .forms import RutaForm

# Configuración especial para que el Admin maneje bien nuestro Usuario personalizado
class UsuarioAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('Información Extra', {'fields': ('rol', 'telefono')}),
    )
    list_display = ('username', 'email', 'rol', 'telefono', 'is_staff')
    list_filter = ('rol', 'is_staff')

# Modificamos el Admin de Ruta
class RutaAdmin(admin.ModelAdmin):
    form = RutaForm
    list_display = ('nombre', 'origen', 'destino')
    search_fields = ('nombre',)

admin.site.register(Usuario, UsuarioAdmin)
admin.site.register(Ruta, RutaAdmin)
admin.site.register(Vehiculo)
admin.site.register(Queja)

