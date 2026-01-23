from django.urls import path
from .views import home, projeto_detail, projeto_create, atividade_create

urlpatterns = [
    path("", home, name="home"),
    path("projetos/novo/", projeto_create, name="projeto_create"),
    path("projetos/<int:pk>/", projeto_detail, name="projeto_detail"),
    path("projetos/<int:pk>/atividades/nova/", atividade_create, name="atividade_create"),
]
