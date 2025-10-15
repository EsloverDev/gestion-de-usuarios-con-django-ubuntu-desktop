from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Servidor_django
import json

@csrf_exempt
def insertar(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        nombre = data.get("nombre", "").strip()
        if not nombre:
            return JsonResponse({"error": "Nombre requerido"}, status=400)
        usuario = Servidor_django.objects.create(nombre=nombre)
        return JsonResponse({"mensaje": "Usuario insertado", "codigo": usuario.id}, status=201)

def usuarios(request):
    if request.method == 'GET':
        data = list(Servidor_django.objects.values())
        return JsonResponse(data, safe=False)

def buscar(request, codigo):
    try:
        usuario = Servidor_django.objects.get(pk=codigo)
        return JsonResponse({"codigo": usuario.id, "nombre": usuario.nombre})
    except Servidor_django.DoesNotExist:
        return JsonResponse({"error": "Usuario no encontrado"}, status=404)

@csrf_exempt
def modificar(request):
    if request.method == 'PUT':
        data = json.loads(request.body)
        codigo = data.get("codigo")
        nombre = data.get("nombre", "").strip()
        if not codigo or not nombre:
            return JsonResponse({"error": "Datos requeridos"}, status=400)
        try:
            usuario = Servidor_django.objects.get(pk=codigo)
            usuario.nombre = nombre
            usuario.save()
            return JsonResponse({"mensaje": "Usuario modificado"})
        except Servidor_django.DoesNotExist:
            return JsonResponse({"error": "Usuario no encontrado"}, status=404)

@csrf_exempt
def eliminar(request, codigo):
    if request.method == 'DELETE':
        try:
            usuario = Servidor_django.objects.get(pk=codigo)
            usuario.delete()
            return JsonResponse({"mensaje": "Usuario eliminado"})
        except Servidor_django.DoesNotExist:
            return JsonResponse({"error": "Usuario no encontrado"}, status=404)

