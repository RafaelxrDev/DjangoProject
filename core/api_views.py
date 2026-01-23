from rest_framework import generics
from .models import Projeto
from .serializers import ProjetoSerializer


class ProjetoListCreateAPIView(generics.ListCreateAPIView):
    queryset = Projeto.objects.all().order_by("-criado_em")
    serializer_class = ProjetoSerializer
