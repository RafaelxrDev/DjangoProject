from django.conf import settings
from django.db import models


class Colaborador(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="colaborador"
    )
    cargo = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return self.user.get_username()


class Projeto(models.Model):
    class Status(models.TextChoices):
        PLANEJADO = "PLANEJADO", "Planejado"
        EM_ANDAMENTO = "EM_ANDAMENTO", "Em andamento"
        CONCLUIDO = "CONCLUIDO", "Concluído"

    nome = models.CharField(max_length=120)
    descricao = models.TextField(blank=True)
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PLANEJADO
    )
    data_inicio = models.DateField(null=True, blank=True)
    data_fim = models.DateField(null=True, blank=True)

    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.nome


class Atividade(models.Model):
    class Status(models.TextChoices):
        A_FAZER = "A_FAZER", "A fazer"
        FAZENDO = "FAZENDO", "Fazendo"
        FEITO = "FEITO", "Feito"

    projeto = models.ForeignKey(
        Projeto,
        on_delete=models.CASCADE,
        related_name="atividades"
    )
    titulo = models.CharField(max_length=120)
    descricao = models.TextField(blank=True)
    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.A_FAZER
    )
    prazo = models.DateField(null=True, blank=True)

    atribuido_para = models.ForeignKey(
        Colaborador,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="atividades"
    )

    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.titulo} ({self.projeto.nome})"

