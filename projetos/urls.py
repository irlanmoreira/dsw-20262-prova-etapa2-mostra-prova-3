from django.urls import path

from . import views

app_name = "projetos"

urlpatterns = [
    # Questão 4d: troque views.index pela classe ProjetoListView
    path("", views.index, name="index"),
    path("<int:pk>/", views.detalhe, name="detalhe"),
    path("novo/", views.ProjetoCreateView.as_view(), name="criar"),
]
