from django.db import models
from django.contrib.auth.models import AbstractUser

# 1. MODELO DE USUARIO PERSONALIZADO
# Heredamos de AbstractUser para tener ya listo el username, password, email, etc.
class Usuario(AbstractUser):
    ROLES = (
        ('admin', 'Administrador'),
        ('dueno', 'Dueño de Vehículo'),
        ('pasajero', 'Pasajero'),
    )
    
    rol = models.CharField(max_length=10, choices=ROLES, default='pasajero')
    telefono = models.CharField(max_length=15, blank=True, null=True)

    def __str__(self):
        return f"{self.username} - {self.get_rol_display()}"

# 2. MODELO RUTA
class Ruta(models.Model):
    nombre = models.CharField(max_length=50, unique=True)
    origen = models.CharField(max_length=100)
    destino = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True, null=True)
    
    # --- CAMBIO IMPORTANTE ---
    # Usamos TextField porque un mapa tiene MILES de caracteres de texto
    coordenadas = models.TextField(
        blank=True, 
        null=True, 
        help_text="Aquí se guardarán las coordenadas (formato JSON) de la línea dibujada."
    )

    def __str__(self):
        return self.nombre

# 3. MODELO VEHICULO
class Vehiculo(models.Model):
    placa = models.CharField(max_length=10, unique=True)
    modelo = models.CharField(max_length=50) # Ej: Toyota Coaster
    capacidad = models.PositiveIntegerField() # Solo números positivos
    
    # Relaciones
    # settings.AUTH_USER_MODEL es la forma correcta de referirse a tu Usuario personalizado
    propietario = models.ForeignKey('gestion.Usuario', on_delete=models.CASCADE, limit_choices_to={'rol': 'dueno'}, related_name='mis_vehiculos')
    ruta_asignada = models.ForeignKey(Ruta, on_delete=models.SET_NULL, null=True, blank=True, related_name='vehiculos_en_ruta')

    def __str__(self):
        return f"{self.placa} ({self.modelo})"

# 4. MODELO QUEJA (RECLAMO)
class Queja(models.Model):
    ESTADOS = (
        ('pendiente', 'Pendiente'),
        ('revision', 'En Revisión'),
        ('resuelto', 'Resuelto'),
    )

    usuario = models.ForeignKey('gestion.Usuario', on_delete=models.CASCADE)
    vehiculo = models.ForeignKey(Vehiculo, on_delete=models.CASCADE, null=True, blank=True)
    asunto = models.CharField(max_length=100)
    descripcion = models.TextField()
    fecha_creacion = models.DateTimeField(auto_now_add=True) # Se pone la fecha sola al crear
    estado = models.CharField(max_length=20, choices=ESTADOS, default='pendiente')

    def __str__(self):
        return f"Queja de {self.usuario.username} - {self.estado}"
