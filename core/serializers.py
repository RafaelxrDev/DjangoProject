from rest_framework import serializers
from .models import Projeto


class ProjetoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Projeto
        fields = ["id", "nome", "descricao", "status", "data_inicio", "data_fim", "criado_em", "atualizado_em"]
