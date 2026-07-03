from rest_framework import viewsets
from .models import Equipment
from .serializers import EquipmentSerializer
from drf_spectacular.utils import extend_schema

@extend_schema(tags=["Equipment"],
              summary="Medical Equipment Management",
              description="API for creating, retrieving, updating and deleting medical equipment")


class EquipmentViewSet(viewsets.ModelViewSet):
    queryset = Equipment.objects.all()
    serializer_class = EquipmentSerializer
    
    filterset_fields = [
        "status",
        "category",
        "department",
    ]
    
    search_fields = [
        "name",
        "manufacturer",
        "model",
        "serial_number",
    ]
    
    ordering_fields = [
        "name",
        "purchase_date",
        "next_maintenance",
    ]
    
    ordering = ["name"]