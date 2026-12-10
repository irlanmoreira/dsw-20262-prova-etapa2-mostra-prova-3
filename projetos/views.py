from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import get_object_or_404, render
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView

from .models import Projeto

# Questão 2b: escreva aqui a importação do ProjetoForm


# Questão 4a: esta função será trocada pela classe ProjetoListView.
# Crie a classe ProjetoListView logo abaixo desta função.
def index(request):
    projetos = Projeto.objects.all()
    return render(request, "projetos/index.html", {"projetos": projetos})


def detalhe(request, pk):
    projeto = get_object_or_404(Projeto, pk=pk)
    return render(request, "projetos/projeto_detail.html", {"projeto": projeto})


# Questão 5g: só quem fez login pode usar esta página
class ProjetoCreateView(CreateView):
    model = Projeto
    # Questão 2c: troque a linha "fields" abaixo por: form_class = ProjetoForm
    fields = ["titulo", "resumo", "area", "orientador"]
    success_url = reverse_lazy("projetos:index")
