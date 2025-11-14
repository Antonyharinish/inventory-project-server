
from django.contrib import admin
from .models import Item

@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "sku", "price", "stock_quantity", "is_active")
    search_fields = ("name", "sku")
