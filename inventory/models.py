import os
from django.db import models
from django.utils.text import slugify


# custom image naming function
def vehicle_image_path(instance, filename):
    name, ext = os.path.splitext(filename)
    return f"vehicles/{slugify(instance.name)}{ext}"


class Vehicle(models.Model):
    CATEGORY_CHOICES = [
        ('car', 'Car'),
        ('bike', 'Bike'),
    ]

    name = models.CharField(max_length=200)
    price = models.IntegerField()
    km_driven = models.IntegerField()
    fuel_type = models.CharField(max_length=50)
    category = models.CharField(max_length=10, choices=CATEGORY_CHOICES)

    # updated image field
    image = models.ImageField(upload_to=vehicle_image_path)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name