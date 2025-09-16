from django.urls import path
from . import views


urlpatterns = [
    path('index', views.index, name='index_prueba')
]

#path(url,vista.funcion,nombre)