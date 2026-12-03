from django.shortcuts import render


def inicio(request):
    contexto = {"titulo": "Mi primera aplicación web"}
    return render(request, "principal/inicio.html", contexto)