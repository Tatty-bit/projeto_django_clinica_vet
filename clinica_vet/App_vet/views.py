from urllib import request
from django.shortcuts import render,redirect
from django.http import HttpResponse




Tutores = [
   {"nome": "Alfredo Gomes", "telefone": "41 991346852", "cpf": "123.456.789-10", "data_nascimento": "1980-05-15", "email": "alfredogomes@gmail.com"},
   {"nome": "Beatriz Silva", "telefone": "41 998765432", "cpf": "109.876.543-21", "data_nascimento": "1990-08-22", "email": " bia@gmail.com"},
   
]

def cadastrar_tutor(request):
    if request.method == "POST":
        nome = request.POST.get("nome")
        telefone = request.POST.get("telefone")
        endereço =request.POST.get("endereco")
        cpf = request.POST.get("cpf")
        data_nascimento = request.POST.get("data_nascimento")
        email = request.POST.get("email")
        

        #validação simples
        if Tutores and nome and telefone and endereço and cpf and data_nascimento and email:
            try:

                nome = float(nome)
                Tutores.append({"nome": nome, "telefone": telefone, "endereço": endereço, "cpf": cpf, "data_nascimento": data_nascimento, "email": email})
            except ValueError:
                pass #
    return render(request,"Inicio.html")
    
    
    
    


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
        return render(request, 'cadastro_animal.html', contexto)
    return render(request, 'cadastro_animal.html')
resultado = "Cadastro realizado com sucesso!"