from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.views.generic.detail import DetailView
from django.views.generic import ListView
from django.urls import reverse, reverse_lazy
from django.contrib import messages
from .models import SolicitacaoOrcamento

def dashboard(request):
    data = {
        'total_pedidos': SolicitacaoOrcamento.objects.all().count(),
        'total_pedidos_aceitos': SolicitacaoOrcamento.objects.filter(status='aceito').count(),
        'total_pedidos_recebidos': SolicitacaoOrcamento.objects.filter(status='recebido').count(),
    }
    return render(request, 'dashboard.html', data)

class CadastrarOrcamento(CreateView):
    model = SolicitacaoOrcamento
    template_name = 'orcamento_cadastrar.html'
    fields = ['nome','email','telefone','data_entrega_desejada','descricao']

    def get_success_url(self):
        messages.add_message(self.request, messages.SUCCESS, "Orçamento cadastrado com sucesso!")
        return reverse('dashboard')

class ListarOrcamento(ListView):
    model = SolicitacaoOrcamento
    template_name = 'orcamento_listar.html'

class DetalhesOrcamento(DetailView):
    model = SolicitacaoOrcamento
    template_name = 'orcamento_detalhes.html'

class EditarOrcamento(UpdateView):
    model = SolicitacaoOrcamento
    template_name = 'orcamento_editar.html'
    fields = ['nome','email','telefone','data_entrega_desejada','descricao','valor_cobrado','custo_desenvolvedor','status','contrato','pago','responsavel','data_finalizacao']
    # fields = '__all__'

    def get_success_url(self):
        messages.add_message(self.request, messages.SUCCESS, "Orçamento alterado com sucesso!")
        return reverse('orcamento_listar')

class RemoverOrcamento(DeleteView):
    model = SolicitacaoOrcamento
    template_name = 'orcamento_confirm_delete.html'

    def get_success_url(self):
        messages.add_message(self.request, messages.SUCCESS, "Orçamento removido com sucesso!")
        return reverse('orcamento_listar')