from rest_framework import serializers
from .models import Product, Order, Shipment

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'

class ShipmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Shipment
        fields = '__all__'

class OrderSerializer(serializers.ModelSerializer):
    shipment = ShipmentSerializer(read_only=True)
    
    class Meta:
        model = Order
        fields = '__all__'
