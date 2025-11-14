
from rest_framework import viewsets, filters, status
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from .models import Item
from .serializers import ItemSerializer
import logging

logger = logging.getLogger(__name__)

class ItemViewSet(viewsets.ModelViewSet):
    """
    CRUD for Item.
    Supports search (name, sku, manufacturer), ordering (price, stock_quantity).
    """
   
    queryset = Item.objects.all().order_by('-id') 
    serializer_class = ItemSerializer
    permission_classes = [AllowAny]  
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'sku', 'manufacturer', 'country_of_origin']
    ordering_fields = ['id','price', 'stock_quantity']
    ordering = ['-id']

    def create(self, request, *args, **kwargs):
        logger.info("Creating item: %s", request.data)
        return super().create(request, *args, **kwargs)

    def update(self, request, *args, **kwargs):
        logger.info("Updating item id=%s data=%s", kwargs.get('pk'), request.data)
        return super().update(request, *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        logger.info("Deleting item id=%s", kwargs.get('pk'))
        return super().destroy(request, *args, **kwargs)

    def list(self, request, *args, **kwargs):
        logger.debug("Listing items, params: %s", request.query_params)
        return super().list(request, *args, **kwargs)
