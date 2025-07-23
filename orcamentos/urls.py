from django.urls import path
from . import views

urlpatterns = [
    path("dashboard", views.dashboard, name="dashboard"),
    path("orcamento_cadastrar", views.CadastrarOrcamento.as_view(), name="orcamento_cadastrar"),
    path("orcamento_listar", views.ListarOrcamento.as_view(), name="orcamento_listar"),
    path("orcamento_detalhes/<int:pk>/", views.DetalhesOrcamento.as_view(), name="orcamento_detalhes"),
    path("orcamento_editar/<int:pk>/", views.EditarOrcamento.as_view(), name="orcamento_editar"),
    path('orcamento_remover/<int:pk>/', views.RemoverOrcamento.as_view(), name='orcamento_remover'),
] 
