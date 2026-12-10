from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    # Questão 5c: coloque aqui as rotas do app contas
    path("", include("projetos.urls")),
]

# Questão 3c: mostre os arquivos de mídia (só em desenvolvimento)
