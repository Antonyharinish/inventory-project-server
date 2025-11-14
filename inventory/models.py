# inventory/models.py
from django.db import models

class Item(models.Model):
    name = models.CharField(max_length=200)
    sku = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    weight_kg = models.DecimalField(max_digits=6, decimal_places=3, default=0)
    manufacturer = models.CharField(max_length=200, blank=True)
    country_of_origin = models.CharField(max_length=100, blank=True)
    stock_quantity = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'items'
        ordering = ['-updated_at']

    def __str__(self):
        return f"{self.name} ({self.sku})"
