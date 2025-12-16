from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Product, Order, Shipment
from .serializers import ProductSerializer, OrderSerializer, ShipmentSerializer
from .tasks import process_shipment, update_shipment_status

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer

    @action(detail=True, methods=['post'])
    def create_shipment(self, request, pk=None):
        order = self.get_object()
        shipment_data = request.data
        shipment = Shipment.objects.create(
            order=order,
            receiver_name=shipment_data.get('receiver_name'),
            receiver_phone=shipment_data.get('receiver_phone'),
            receiver_address=shipment_data.get('receiver_address'),
            weight=shipment_data.get('weight'),
            cod_amount=shipment_data.get('cod_amount', 0)
        )
        order.shipment = shipment
        order.save()
        process_shipment.delay(shipment.id)
        return Response({"message": "Shipment created and booking started"}, status=status.HTTP_201_CREATED)

    @action(detail=True, methods=['get'])
    def track_shipment(self, request, pk=None):
        order = self.get_object()
        shipment = order.shipment
        if shipment and shipment.tracking_number:
            update_shipment_status.delay(shipment.id)
            serializer = ShipmentSerializer(shipment)
            return Response(serializer.data)
        return Response({"error": "Shipment not found or not booked yet"}, status=status.HTTP_404_NOT_FOUND)
