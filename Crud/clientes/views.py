from django.shortcuts import render

# Create your views here.
def index(request):   
     return render(request, 'clientes/index.html')


def clientes(request):
    return render(request, 'clientes/clientes.html')
