from rest_framework import viewsets, permissions, generics
from benefit.models import Benefitiary, MensalBenefit
from benefit.api.serializers import BenefitiarySerializer, MensalBenefitSerializer
from rest_framework.filters import OrderingFilter, SearchFilter
from django_filters.rest_framework.backends import DjangoFilterBackend

class BenefitiaryViewSet(viewsets.ModelViewSet):
    queryset = Benefitiary.objects.all()
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = BenefitiarySerializer

    ordering_fields = ["-benefits__value"]
    filter_backends = [DjangoFilterBackend, OrderingFilter, SearchFilter]
    
    filterset_fields = {
        "benefits__benefit_type": ["exact"],
    }

    def get_queryset(self):
        qs = super().get_queryset()
        user = self.request.user
        return qs.filter(assistent=user)
    
    def get_object(self):
        # Importante para garantir o Acess Control
        obj = super().get_object()
        if obj.user != self.request.user:
            raise PermisionDenied()
        return obj

    def perform_create(self, serializer):
        user = self.request.user
        serializer.save(assistent=user)



class MensalBenefitCreateRetrieveViewSet(generics.mixins.CreateModelMixin, generics.mixins.RetrieveModelMixin, viewsets.GenericViewSet):
    queryset = MensalBenefit.objects.all()
    serializer_class = MensalBenefitSerializer
    permission_classes = [permissions.IsAuthenticated]
    lookup_field = "id"

        

