from django.http import HttpResponse
from django.shortcuts import render

def index(request):
    return render(request, 'index.html')
    
def principal(request):
    return render(request, 'principal.html')
    
def secundario(request):
    return render(request, 'secundario.html')
    