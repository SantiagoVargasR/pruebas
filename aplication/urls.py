from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('datos/', views.datos, name='datos'),
    path('create_datos/', views.create_datos, name='create_datos'),
    path('complete/',views.complete, name='complete'),
]