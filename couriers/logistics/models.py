from django.db import models
from django.contrib.auth.models import User

class Product(models.Model):
    name = models.CharField(max_length=255)
    price = models.FloatField()
    stock = models.IntegerField(default=0)

class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    delivery_service = models.CharField(max_length=100, default="Elite Logistics")
    created_at = models.DateTimeField(auto_now_add=True)

    # if you want to access shipment from order, you can use related_name in Shipment
    # shipment = models.OneToOneField('Shipment', on_delete=models.SET_NULL, null=True, blank=True)

class Shipment(models.Model):
    order = models.OneToOneField(
        Order, 
        on_delete=models.CASCADE, 
        related_name='shipment'  # this allows order.shipment to access the shipment
    )
    receiver_name = models.CharField(max_length=255)
    receiver_phone = models.CharField(max_length=20)
    receiver_address = models.TextField()
    weight = models.FloatField()
    cod_amount = models.FloatField(default=0)
    tracking_number = models.CharField(max_length=100, blank=True, null=True)
    status = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
