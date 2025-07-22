from django.shortcuts import render
from django.contrib.auth import logout
from django.shortcuts import redirect
from orcamentos.models import SolicitacaoOrcamento
from django.contrib import messages
from datetime import datetime, date

# landing page inicial + formulário de captura de orçamentos
def index(request):
    if request.method == 'POST':
        nome = request.POST.get('nome')
        email = request.POST.get('email')
        telefone = request.POST.get('telefone')
        data_entrega_desejada = request.POST.get('data_entrega_desejada').strip()
        # orcamento_estimado = request.POST.get('orcamento_estimado')
        descricao = request.POST.get('descricao')

        # validação do 
        erros = []
        if data_entrega_desejada:
            try:
                data_entrega_desejada = datetime.strptime(data_entrega_desejada, '%Y-%m-%d').date()
                
                # Verifica se é anterior ao dia de hoje
                if data_entrega_desejada < date.today():
                    erros.append('A data de entrega não pode ser anterior ao dia atual.')

            except ValueError:
                erros.append('Data de entrega desejada inválida. Use o formato AAAA-MM-DD.')

        if erros:
            for erro in erros:
                messages.warning(request, erro)
        else:

            orcamento = SolicitacaoOrcamento(
                nome = nome,
                email = email,
                telefone = telefone,
                data_entrega_desejada = data_entrega_desejada,
                # orcamento_estimado = orcamento_estimado,
                descricao = descricao,
            ) 

            orcamento.save()
            return redirect('orcamento_solicitado')

    return render(request, 'index.html', {'today': date.today().isoformat()})

# página de sucesso ao solicitar orçamento
def orcamento_solicitado(request):
    return render(request, 'orcamento_solicitado.html')

# logout do usuário
def logout_view(request):
    logout(request)
    return redirect('login')

