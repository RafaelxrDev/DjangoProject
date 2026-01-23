from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token
from .api_views import ProjetoListCreateAPIView

urlpatterns = [
    path("token/", obtain_auth_token, name="api_token"),
    path("projetos/", ProjetoListCreateAPIView.as_view(), name="api_projetos"),
]
