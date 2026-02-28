from django.urls import path
from calculadora.views import index
from . import views

urlpatterns = [
    path('',index, name='index'),
    path('calculadora/dashboard', views.dashboard, name='dash'),
]   

#SETUP.urls-----> notas.urls----->funçao index (views.py)---->renderizar pagina web