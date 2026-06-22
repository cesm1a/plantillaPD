from django.urls import path
from . import views
urlpatterns = [
    path('', views.index, name='home'),
    path('clientes/', views.clientes, name='clientes'),
  
]
