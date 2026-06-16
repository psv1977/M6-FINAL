from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required

from .forms import RegistroUsuarioForm, LoginUsuarioForm


def home(request):
    contexto = {
        "nombre_biblioteca": "Biblioteca Pública Digital",
        "descripcion": "Un espacio digital inspirado en las grandes bibliotecas públicas, creado para conectar con las grandes bibliotecas del mundo",
    }
    return render(request, "biblioteca/home.html", contexto)


def registro(request):
    if request.method == "POST":
        form = RegistroUsuarioForm(request.POST)

        if form.is_valid():
            usuario = form.save()
            login(request, usuario)
            return redirect("panel")
    else:
        form = RegistroUsuarioForm()

    return render(request, "biblioteca/registro.html", {"form": form})


def login_usuario(request):
    if request.method == "POST":
        form = LoginUsuarioForm(request, data=request.POST)

        if form.is_valid():
            usuario = form.get_user()
            login(request, usuario)
            return redirect("panel")
    else:
        form = LoginUsuarioForm()

    return render(request, "biblioteca/login.html", {"form": form})


def logout_usuario(request):
    logout(request)
    return redirect("home")


@login_required
def panel_usuario(request):
    contexto = {
        "libros_destacados": [
            "Cien años de soledad",
            "Viaje al centro de la Tierra",
            "Don Quijote de la Mancha",
            "Orgullo y prejuicio",
        ],
        "servicios": [
            "Reserva de libros",
            "Consulta de catálogo",
            "Actividades culturales",
            "Club de lectura",
        ],
    }
    return render(request, "biblioteca/panel.html", contexto)