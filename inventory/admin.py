
from django.contrib import admin
from .models import Item

@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'sku', 'price', 'stock_quantity', 'is_active', 'updated_at')
    list_filter = ('is_active', 'manufacturer', 'country_of_origin')
    search_fields = ('name', 'sku', 'manufacturer')
