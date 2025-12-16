from celery import shared_task
from .models import Shipment
from .selenium_service import book_shipment, track_shipment

@shared_task
def process_shipment(shipment_id):
    shipment = Shipment.objects.get(id=shipment_id)
    tracking_no = book_shipment(shipment)
    shipment.tracking_number = tracking_no
    shipment.save()

@shared_task
def update_shipment_status(shipment_id):
    shipment = Shipment.objects.get(id=shipment_id)
    if shipment.tracking_number:
        shipment.status = track_shipment(shipment.tracking_number)
        shipment.save()
