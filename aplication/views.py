from django.shortcuts import render, redirect
from .forms import CreateNewUser
from .models import datos_usuarios


# Create your views here.
def index(request):
    return render(request, "index.html")


def datos(request):
    datos = list(datos_usuarios.objects.values())
    return render(request, "datos.html", {"datos": datos})

def create_datos(request):
    if request.method == "GET":
        return render(request, "create_datos.html", {"form": CreateNewUser()})
    else:
        datos_usuarios.objects.create(
            nombre=request.POST[
                "nombre"],  # POST es el metodo que se usa para enviar datos al servidor
            mensaje=request.POST["mensaje"],
            email=request.POST["email"],),
        return redirect("complete")

def complete(request):
    return render(request, "complete.html")