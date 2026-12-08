from django.shortcuts import render


def inicio(request):
    contexto = {"titulo": "Mi primera aplicación web"}
    return render(request, "principal/inicio.html", contexto)

def acerca(request):
    return render(request, "principal/acerca.html")

def contacto(request):
    return render(request, "principal/contacto.html")