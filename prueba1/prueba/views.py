from django.shortcuts import render, HttpResponse
from datetime import datetime
# Create your views here., controladores que permiten ver si se usan modelos o templates

# si o si necesita de un parametro request para una vista, aqui validamos, programacion neta, estructuras de control, etc
def index(request):
    #return HttpResponse("Mi primer jango")
    hoy = datetime.now
    return render(request,'index.html',{'ll':hoy})
    #render usa dos parametros, el request y la plantilla, solo en aqui se coloca la extencion, render se direcciona automaticamente en render