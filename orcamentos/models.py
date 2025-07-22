from django.conf import settings
from django.db import models
from datetime import date

class SolicitacaoOrcamento(models.Model):
    STATUS_CHOICES = [
        ('recebido', 'Recebido'),
        ('aceito', 'Aceito'),
        ('recusado', 'Recusado'),
        ('finalizado', 'Finalizado'),
        ('cancelado', 'Cancelado'),
    ]
    
    nome = models.CharField(max_length=100)
    email = models.EmailField()
    telefone = models.CharField(max_length=20, blank=True)
    descricao = models.TextField("Descrição")
    data_recebimento = models.DateTimeField("Data de Recebimento", auto_now_add=True)
    data_entrega_desejada = models.DateField("Data de Entrega Desejada", null=True, blank=True)
    data_finalizacao = models.DateField("Data de Finalização", null=True, blank=True)

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='recebido')
    # orcamento_estimado = models.CharField("Orçamento Estimado", max_length=100, blank=True)

    # Desenvolvedor responsável
    responsavel = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='orcamentos_responsaveis'
    )

    # Gestão financeira
    pago = models.BooleanField(default=False, verbose_name="Orçamento Pago")
    valor_cobrado = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    custo_desenvolvedor = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    contrato = models.FileField(upload_to='contrato/', null=True, blank=True)


    def lucro(self):
        if self.valor_cobrado is not None and self.custo_desenvolvedor is not None:
            return self.valor_cobrado - self.custo_desenvolvedor
        return None
    
    def dias_para_entrega(self):
        if self.data_entrega_desejada:
            hoje = date.today()
            dias = (self.data_entrega_desejada - hoje).days
            return dias
        return None

    def __str__(self):
        return f"{self.nome} - {self.status}"
