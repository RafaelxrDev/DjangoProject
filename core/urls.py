from django.urls import path
from .views import home, projeto_detail

urlpatterns = [
    path("", home, name="home"),
    path("projetos/<int:pk>/", projeto_detail, name="projeto_detail"),
]
