from django.shortcuts import render
from .models import calculadora
from django.http import HttpResponse

"""def calculadora_list(request):
    calculadora = calculadora.objects.all()
    return render(request,'calculadora/calculadora_list.html',{'calculadora' : calculadora})"""


def index(request):
    res = 0
    if request.method == 'POST':
        num1 = float(request.POST.get('num1', 0))
        num2 = float(request.POST.get('num2', 0))
        op = request.POST.get('operacao')
        
        if op == '+': res = num1 + num2
        elif op == '-': res = num1 - num2
        elif op == '*': res = num1 * num2
        elif op == '/': res = num1 / num2 if num2 != 0 else 'Erro'
        
    print(res) (request, 'index.html', {'resultado': res})




def index(request):
    return render(request,'index.html')

def dashboard(request):
    return render(request, 'dasboard.html')
# Create your views here.
