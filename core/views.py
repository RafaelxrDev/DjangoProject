from django.shortcuts import render, get_object_or_404
from .models import Projeto


def home(request):
    projetos = Projeto.objects.all().order_by("-criado_em")
    return render(request, "home.html", {"projetos": projetos})


def projeto_detail(request, pk):
    projeto = get_object_or_404(Projeto, pk=pk)
    return render(request, "projeto_detail.html", {"projeto": projeto})
