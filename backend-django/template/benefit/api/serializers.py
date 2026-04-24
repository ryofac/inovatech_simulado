from benefit.models import Benefitiary, MensalBenefit
from rest_framework import serializers
from rest_framework.serializers import ValidationError
from decimal import Decimal


class MensalBenefitSerializer(serializers.ModelSerializer):
    benefitiary = serializers.PrimaryKeyRelatedField(queryset=Benefitiary.objects.all())
    value = serializers.DecimalField(decimal_places=2, min_value=100, max_digits=10)

    class Meta:
        model = MensalBenefit
        fields = ["benefit_type", "value", "consession_date", "benefitiary"]
        read_only_fields = []
    
    def validate(self, attrs):
        fields = self.initial_data
        benefitiary_id = fields.get("benefitiary")
        benefitiary_obj = Benefitiary.objects.get(id=benefitiary_id)
        if not benefitiary_obj.is_elegible(): 
            raise ValidationError("Renda não elegível")
        if not benefitiary_obj.mensal_benefit_sum() + Decimal(fields.get("value")) <= 800:
            raise ValidationError("Benefícios ultrapassaram teto permitido (R$800.00)")
        return super().validate(attrs)          

class BenefitiarySerializer(serializers.ModelSerializer):
    benefits = MensalBenefitSerializer(many=True, read_only=True)

    class Meta:
        model = Benefitiary
        exclude = ["assistent"]