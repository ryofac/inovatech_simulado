from django.contrib import admin
from .models import Benefitiary, MensalBenefit

@admin.register(Benefitiary)
class BenefitiaryAdmin(admin.ModelAdmin):
    pass


@admin.register(MensalBenefit)
class BenefitAdmin(admin.ModelAdmin):
    pass