from django.db import models

# Create your models here. 

#Las tablas se hacen en base a los requerimientos, las clases que se van a transformar en tablas

class Persona(models.Model):
    attrl = models.CharField()