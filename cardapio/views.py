from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def pizza_do_dia(request):
    return render(request, 'pizza_do_dia.html')

def promocoes(request):
    return render(request, 'promocoes.html')