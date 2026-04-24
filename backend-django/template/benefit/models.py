import uuid

from django.db import models
from django.contrib.auth import get_user_model


User = get_user_model()

class Benefitiary(models.Model):
    """
    Modelo que define o beneficiário da aplicação
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    nome = models.CharField(max_length=50)
    cpf = models.CharField(max_length=11, unique=True)
    familiar_mensal_wage = models.DecimalField(decimal_places=2, max_digits=10)
    assistent = models.ForeignKey(User, on_delete=models.CASCADE, related_name="benefitiaries")

    def is_elegible(self):
        """
        Define se o beneficiário tem sua renda mensal elegível
        """
        return self.familiar_mensal_wage < 1500
    
    def mensal_benefit_sum(self):
        benefits = self.benefits.all()
        sum = 0
        for benefit in benefits:
            sum += benefit.value
        return sum

class MensalBenefit(models.Model):
    """
    Modelo que define o benefício a ser recebido por um beneficiário
    """
    class BenefitTypes(models.TextChoices):
        """
        Definição dos tipos possíveis de benefício a serem recebidos
        """
        alimentacao = "alimentacao", "ALIMENTACAO"
        gas = "gas", "GAS"
        transport = "transporte", "TRANSPORTE"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    benefitiary = models.ForeignKey(Benefitiary, on_delete=models.CASCADE, related_name="benefits")
    benefit_type = models.CharField(choices=BenefitTypes)
    value = models.DecimalField(decimal_places=2, max_digits=10)
    consession_date = models.DateField(auto_now_add=True)

