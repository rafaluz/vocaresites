from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.views.generic.detail import DetailView
from django.views.generic import ListView
from django.urls import reverse, reverse_lazy
from django.contrib import messages
from .models import SolicitacaoOrcamento
from django.db.models import Case, When, IntegerField
import os
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin

@login_required
def dashboard(request):
    data = {
        'total_pedidos': SolicitacaoOrcamento.objects.all().count(),
        'total_pedidos_aceitos': SolicitacaoOrcamento.objects.filter(status='aceito').count(),
        'total_pedidos_recebidos': SolicitacaoOrcamento.objects.filter(status='recebido').count(),
    }
    return render(request, 'dashboard.html', data)


class CadastrarOrcamento(LoginRequiredMixin, CreateView):
    model = SolicitacaoOrcamento
    template_name = 'orcamento_cadastrar.html'
    fields = ['nome','email','telefone','data_entrega_desejada','descricao']

    def get_success_url(self):
        messages.add_message(self.request, messages.SUCCESS, "Orçamento cadastrado com sucesso!")
        return reverse('dashboard')

class ListarOrcamento(LoginRequiredMixin, ListView):
    model = SolicitacaoOrcamento
    template_name = 'orcamento_listar.html'
    
    # ordenar po status (recebido, aceito) e por data de recebimento
    def get_queryset(self):
        prioridade_status = Case(
            When(status='recebido', then=0),
            When(status='aceito', then=1),
            default=2,
            output_field=IntegerField(),
        )
        return SolicitacaoOrcamento.objects.annotate(
            prioridade=prioridade_status
        ).order_by('prioridade', '-data_recebimento')

class DetalhesOrcamento(LoginRequiredMixin, DetailView):
    model = SolicitacaoOrcamento
    template_name = 'orcamento_detalhes.html'

class EditarOrcamento(LoginRequiredMixin, UpdateView):
    model = SolicitacaoOrcamento
    template_name = 'orcamento_editar.html'
    fields = ['nome','email','telefone','data_entrega_desejada','descricao','valor_cobrado','custo_desenvolvedor','status','contrato','pago','responsavel','data_finalizacao']
    # fields = '__all__'

    def form_valid(self, form):
        # Verifica se o arquivo foi alterado
        orcamento = form.instance
        if 'contrato' in form.changed_data:
            orcamento_antigo = self.get_object()
            if orcamento_antigo.contrato:
                caminho_arquivo_antigo = orcamento_antigo.contrato.path
                if os.path.isfile(caminho_arquivo_antigo):
                    os.remove(caminho_arquivo_antigo)

        messages.success(self.request, "Orçamento alterado com sucesso!")
        return super().form_valid(form)

    def get_success_url(self):
        # messages.add_message(self.request, messages.SUCCESS, "Orçamento alterado com sucesso!")
        return reverse('orcamento_listar')

class RemoverOrcamento(LoginRequiredMixin, DeleteView):
    model = SolicitacaoOrcamento
    template_name = 'orcamento_confirm_delete.html'

    def get_success_url(self):
        messages.add_message(self.request, messages.SUCCESS, "Orçamento removido com sucesso!")
        return reverse('orcamento_listar')