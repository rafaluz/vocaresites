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

# modelos de sites
def modelos_sites(request):
    modelos = [
        {'id':1,'nome':'Academia Titan','categoria':'Institucional','caminho':'img/templates_sites/institucional-academiatitan.avif'},
        {'id':2,'nome':'Arrecada Mais','categoria':'Página de Produto','caminho':'img/templates_sites/arrecada-mais.webp'},
        {'id':3,'nome':'Empresa de Turismo','categoria':'Institucional','caminho':'img/templates_sites/institucional-empresaturismo.webp'},
        {'id':4,'nome':'Pet Shop','categoria':'Institucional','caminho':'img/templates_sites/institucional.petshop.webp'},
        {'id':5,'nome':'Loja Shopee','categoria':'E-commerce','caminho':'img/templates_sites/loja-shopee.webp'},
        {'id':6,'nome':'Loja Elixir','categoria':'E-commerce','caminho':'img/templates_sites/loja-elixir.webp'},
        {'id':7,'nome':'Loja Richar','categoria':'E-commerce','caminho':'img/templates_sites/loja-richar.webp'},
        {'id':8,'nome':'Médico','categoria':'Portfólio','caminho':'img/templates_sites/portfolio-medico.webp'},
        {'id':9,'nome':'Marmita','categoria':'Página de Produto','caminho':'img/templates_sites/produto-marmita.webp'},
        {'id':10,'nome':'Vapor','categoria':'Institucional','caminho':'img/templates_sites/vapor.webp'},
        {'id':11,'nome':'Veloza','categoria':'Portfólio','caminho':'img/templates_sites/veloza.webp'},
        {'id':12,'nome':'Painel Solar','categoria':'Institucional','caminho':'img/templates_sites/painelsolar.webp'},
        {'id':13,'nome':'Maquiagem','categoria':'Página de Produto','caminho':'img/templates_sites/maquiagem.webp'},
        {'id':14,'nome':'Score','categoria':'Página de Produto','caminho':'img/templates_sites/score.webp'},
        {'id':15,'nome':'Score 2','categoria':'Página de Produto','caminho':'img/templates_sites/score2.webp'},
        {'id':16,'nome':'Serviços','categoria':'Serviço','caminho':'img/templates_sites/servicos.webp'},
        {'id':17,'nome':'Simple','categoria':'Captura de Leads','caminho':'img/templates_sites/simple.webp'},
        {'id':18,'nome':'TikTok','categoria':'Página de Produto','caminho':'img/templates_sites/tiktok.webp'},
        {'id':19,'nome':'Enigma','categoria':'Portfólio','caminho':'img/templates_sites/enigma.webp'},
        {'id':20,'nome':'Geladinho','categoria':'Página de Produto','caminho':'img/templates_sites/geladinho.webp'},
        {'id':21,'nome':'VSL','categoria':'Venda Direta (VSL)','caminho':'img/templates_sites/vsl.webp'},
        {'id':22,'nome':'WhatsApp','categoria':'Página de Produto','caminho':'img/templates_sites/whatsapp.webp'},
        {'id':23,'nome':'Youtube','categoria':'Página de Produto','caminho':'img/templates_sites/youtube.webp'},
        {'id':24,'nome':'Advogado','categoria':'Portfólio','caminho':'img/templates_sites/advogado.webp'},
        {'id':25,'nome':'Bitcoin','categoria':'Captura de Leads','caminho':'img/templates_sites/Bitcoin.webp'},
        {'id':26,'nome':'BlackCap','categoria':'Página de Produto','caminho':'img/templates_sites/blackcap.webp'},
        {'id':27,'nome':'Blaze','categoria':'Página de Produto','caminho':'img/templates_sites/Blaze.webp'},
        {'id':28,'nome':'Canva','categoria':'Página de Produto','caminho':'img/templates_sites/Canva.webp'},
        {'id':29,'nome':'Agência','categoria':'Captura de Leads','caminho':'img/templates_sites/captura-agencia.webp'},
        {'id':30,'nome':'Culinária','categoria':'Captura de Leads','caminho':'img/templates_sites/captura-culinaria.webp'},
        {'id':31,'nome':'Evento','categoria':'Captura de Leads','caminho':'img/templates_sites/captura-evento.webp'},
        {'id':32,'nome':'Cigarro','categoria':'Captura de Leads','caminho':'img/templates_sites/Cigarro.webp'},
        {'id':33,'nome':'copy','categoria':'Serviço','caminho':'img/templates_sites/copy.webp'},
        {'id':34,'nome':'cripto','categoria':'Página de Produto','caminho':'img/templates_sites/cripto.webp'},
        {'id':35,'nome':'Crochê','categoria':'Página de Produto','caminho':'img/templates_sites/croche.webp'},
        {'id':36,'nome':'Emagrecimento','categoria':'Captura de Leads','caminho':'img/templates_sites/emagrecimento.webp'},
        {'id':37,'nome':'Emagrecimento 2','categoria':'Captura de Leads','caminho':'img/templates_sites/emagrecimento2.webp'},
        {'id':38,'nome':'Encapsulado','categoria':'Página de Produto','caminho':'img/templates_sites/encapsulado.webp'},
        {'id':39,'nome':'Encapsulado2','categoria':'Página de Produto','caminho':'img/templates_sites/encapsulado2.webp'},
        {'id':40,'nome':'Encapsulado3','categoria':'Página de Produto','caminho':'img/templates_sites/encapsulado3.webp'},
        {'id':41,'nome':'Encapsulado4','categoria':'Página de Produto','caminho':'img/templates_sites/encapsulado4.webp'},
        {'id':42,'nome':'Fornecedor','categoria':'Captura de Leads','caminho':'img/templates_sites/fornecedor.webp'},
        {'id':43,'nome':'Google Ads','categoria':'Captura de Leads','caminho':'img/templates_sites/googleads.webp'},
        {'id':44,'nome':'Instagram','categoria':'Página de Produto','caminho':'img/templates_sites/instagram.webp'},
        {'id':45,'nome':'IPTV','categoria':'Captura de Leads','caminho':'img/templates_sites/iptv.webp'},
        {'id':46,'nome':'IPTV 2','categoria':'Captura de Leads','caminho':'img/templates_sites/iptv2.webp'},
        {'id':47,'nome':'Joelheira','categoria':'Página de Produto','caminho':'img/templates_sites/joelheira.webp'},
        {'id':48,'nome':'Jogos','categoria':'Captura de Leads','caminho':'img/templates_sites/jogos.webp'},
        {'id':49,'nome':'Legacy','categoria':'Captura de Leads','caminho':'img/templates_sites/legacy.webp'},
        {'id':50,'nome':'Marketing Digital','categoria':'Captura de Leads','caminho':'img/templates_sites/marketingdigital.webp'},
        {'id':51,'nome':'MegaFlyer','categoria':'Serviço','caminho':'img/templates_sites/megaflyer.webp'},
        {'id':52,'nome':'Meta Ads','categoria':'Serviço','caminho':'img/templates_sites/metaads.webp'},
        {'id':53,'nome':'Nougoy','categoria':'Institucional','caminho':'img/templates_sites/nougoy.webp'},
        # {'id':54,'nome':'Pedido Concluido','categoria':'Obrigado','caminho':'img/templates_sites/obrigado-pedidoconcluido.webp'},
        {'id':55,'nome':'Pack','categoria':'Captura de Leads','caminho':'img/templates_sites/pack.webp'},
        {'id':56,'nome':'Manicure','categoria':'Serviço','caminho':'img/templates_sites/manicure.webp'},
        {'id':57,'nome':'Pascoa','categoria':'Evento','caminho':'img/templates_sites/pascoa.webp'},
        {'id':58,'nome':'Perfect','categoria':'Página de Produto','caminho':'img/templates_sites/perfect.webp'},
        {'id':59,'nome':'Pets','categoria':'Evento','caminho':'img/templates_sites/pets.webp'},
        {'id':60,'nome':'Poses','categoria':'Evento','caminho':'img/templates_sites/poses.webp'},
        {'id':61,'nome':'Precoce','categoria':'Captura de Leads','caminho':'img/templates_sites/precoce.webp'},
        {'id':62,'nome':'Princess','categoria':'Evento','caminho':'img/templates_sites/princess.webp'},
        {'id':63,'nome':'Progress','categoria':'Evento','caminho':'img/templates_sites/progress.webp'},
        {'id':64,'nome':'Relacionamento','categoria':'Página de Produto','caminho':'img/templates_sites/relacionamento.webp'},
        {'id':65,'nome':'Relacionamento 2','categoria':'Página de Produto','caminho':'img/templates_sites/relacionamento2.webp'},
        {'id':66,'nome':'Relógio','categoria':'Página de Produto','caminho':'img/templates_sites/relogio.webp'},
        {'id':67,'nome':'Relógio 2','categoria':'Página de Produto','caminho':'img/templates_sites/relogio2.webp'},
        {'id':68,'nome':'Roleta','categoria':'Página de Produto','caminho':'img/templates_sites/roleta.webp'},
        {'id':69,'nome':'Upsell Dieta','categoria':'Upsell','caminho':'img/templates_sites/upsell-dieta.webp'},
        {'id':70,'nome':'Upsell Encapsulado','categoria':'Upsell','caminho':'img/templates_sites/upsell-encapsulado.webp'},
        {'id':71,'nome':'Upsell Finaças','categoria':'Upsell','caminho':'img/templates_sites/upsell-finaças.webp'},
        {'id':72,'nome':'Upsell Financeiro','categoria':'Upsell','caminho':'img/templates_sites/upsell-financeiro.webp'},
        {'id':73,'nome':'Upsell Geral','categoria':'Upsell','caminho':'img/templates_sites/upsell-geral.webp'},
        {'id':74,'nome':'Upsell Trader','categoria':'Upsell','caminho':'img/templates_sites/upsell-trader.webp'},
        {'id':75,'nome':'VSL Cassino','categoria':'Venda Direta (VSL)','caminho':'img/templates_sites/vsl-cassino.webp'},
        {'id':76,'nome':'VSL Cigarro','categoria':'Venda Direta (VSL)','caminho':'img/templates_sites/vsl-cigarro.webp'},
        {'id':77,'nome':'VSL Confeitaria','categoria':'Venda Direta (VSL)','caminho':'img/templates_sites/vsl-confeitaria.webp'},
        {'id':78,'nome':'Academia dos Anúncios 2','categoria':'Página de Produto','caminho':'img/templates_sites/academia-dos-anuncios2.webp'},
        {'id':79,'nome':'Advetorial Cigarro','categoria':'Advetorial','caminho':'img/templates_sites/advetorial-cigarro.webp'},
        {'id':80,'nome':'Advetorial Emagrecer','categoria':'Advetorial','caminho':'img/templates_sites/advetorial-emagrecer.webp'},
    ]

    categorias = sorted(list(set(modelo['categoria'] for modelo in modelos)))
    # | Categoria             | Descrição breve                                                             |
    # | --------------------- | --------------------------------------------------------------------------- |
    # | **Página de Produto** | Página focada em apresentar e vender um único produto                       |
    # | **VSL**               | Página com vídeo de vendas e botão de ação                                  |
    # | **Captura de Leads**  | Página para coletar contatos (nome, e-mail, WhatsApp, etc.)                 |
    # | **Advertorial**       | Página estilo blog/notícia usada para convencer antes da venda              |
    # | **Institucional**     | Apresentação de empresa ou profissional com serviços e contato              |
    # | **Portfólio**         | Mostra projetos ou trabalhos profissionais com destaque visual              |
    # | **Evento**            | Divulga e converte participantes para eventos ou workshops                  |
    # | **Serviço**           | Promove a venda de serviços específicos, com foco no agendamento ou contato |

    return render(request, 'modelos_sites.html', {'modelos':modelos,'categorias': categorias})
