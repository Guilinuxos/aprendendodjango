from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def home(request):
    return HttpResponse("Bem-vindo à minha aplicação web!")

def contatos(request):
    return HttpResponse("Contate-nos")

def sobre(request):
    return HttpResponse("Sobre nós:")