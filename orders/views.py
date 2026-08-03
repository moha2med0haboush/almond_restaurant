from django.shortcuts import render
from rest_framework.generics import ListAPIView , CreateAPIView , RetrieveUpdateDestroyAPIView
from .models import Order , OrderItem
from .serializers import OrderSerializer , OrderItemSerializer
# Create your views here.

class OrderListView(ListAPIView):
    queryset = Order.objects.all().order_by('-created_at')
    serializer_class = OrderSerializer

class OrderItemListView(ListAPIView):
    queryset = OrderItem.objects.all()
    serializer_class = OrderItemSerializer

class OrderCreatView(CreateAPIView):
    queryset = Order.objects.all()
    serializer_class =OrderSerializer

class OrderItemCreatView(CreateAPIView):
    queryset = OrderItem.objects.all()
    serializer_class = OrderItemSerializer

class OrderDetailView(RetrieveUpdateDestroyAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer