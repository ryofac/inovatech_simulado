from rest_framework.routers import DefaultRouter
from benefit.api.views import BenefitiaryViewSet, MensalBenefitCreateRetrieveViewSet

from django.urls import path

router = DefaultRouter()
router.register("benefitiary", BenefitiaryViewSet)
router.register("benefit", MensalBenefitCreateRetrieveViewSet)

urlpatterns = [
] + router.urls