from django.shortcuts import render, get_object_or_404
from .models import Vehicle

def home(request):
    vehicles = Vehicle.objects.all()
    return render(request, 'index.html', {'vehicles': vehicles})

def vehicle_detail(request, id):
    vehicle = get_object_or_404(Vehicle, id=id)
    return render(request, 'vehicle_detail.html', {'vehicle': vehicle})

