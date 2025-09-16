from django.contrib import admin

#importar el modelo para que reconozca

from .models import Persona

# Register your models here. Registrados de la carpeta models.py, todos los modelos

admin.site.register(
    Persona, #, Persona2, Persona3, se puede poner mas
)