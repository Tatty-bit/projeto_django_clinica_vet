from urllib import request
from django.shortcuts import render,redirect
from django.http import HttpResponse




def home (request):
    return render (request, "Inicio.html",)



def cadastrar_tutor(request):
    if request.method == "POST":
        nome = request.POST.get('nome')
        telefone = request.POST.get('telefone')
        email = request.POST.get('email')
        pet = request.POST.get('pet')

        contexto = {
            'nome': nome,
            'telefone': telefone,
            'email': email,
            'pet': pet
        }

    return render(request, "Cadastro_tutor.html", contexto if request.method == "POST" else {})


def cadastrar_animal(request):
    if request.method == 'POST':
        tutor = request.POST.get('tutor')
        tipo_animal = request.POST.get('tipo_animal')
        raca = request.POST.get('raca')
        nome_animal = request.POST.get('nome_animal')
        idade_animal = request.POST.get('idade_animal')
        peso_animal = request.POST.get('peso_animal')
        contexto = {
            'tutor': tutor,
            'tipo_animal': tipo_animal,
            'raca': raca,
            'nome_animal': nome_animal,
            'idade_animal': idade_animal,
            'peso_animal': peso_animal
        }

    return render(request, 'cadastro_animal.html')
