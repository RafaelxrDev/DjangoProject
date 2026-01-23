from django.shortcuts import render, get_object_or_404, redirect
from .models import Projeto
from .forms import ProjetoForm, AtividadeForm


def home(request):
    projetos = Projeto.objects.all().order_by("-criado_em")
    return render(request, "home.html", {"projetos": projetos})


def projeto_detail(request, pk):
    projeto = get_object_or_404(Projeto, pk=pk)
    return render(request, "projeto_detail.html", {"projeto": projeto})


def projeto_create(request):
    if request.method == "POST":
        form = ProjetoForm(request.POST)
        if form.is_valid():
            projeto = form.save()
            return redirect("projeto_detail", pk=projeto.pk)
    else:
        form = ProjetoForm()

    return render(request, "projeto_form.html", {"form": form})


def atividade_create(request, pk):
    projeto = get_object_or_404(Projeto, pk=pk)

    if request.method == "POST":
        form = AtividadeForm(request.POST)
        if form.is_valid():
            atividade = form.save(commit=False)
            atividade.projeto = projeto
            atividade.save()
            return redirect("projeto_detail", pk=projeto.pk)
    else:
        form = AtividadeForm()

    return render(request, "atividade_form.html", {"form": form, "projeto": projeto})
