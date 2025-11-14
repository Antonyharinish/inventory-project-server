
from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from .views import ItemViewSet

router = routers.DefaultRouter()
router.register(r'items', ItemViewSet, basename='item')


urlpatterns = [
    path('', include(router.urls)),
]

