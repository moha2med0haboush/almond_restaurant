from django.urls import path
from .views import OrderListView , OrderItemListView , OrderCreatView , OrderItemCreatView,OrderDetailView

urlpatterns = [
   path('orders/',OrderListView.as_view()),
   #path('orderItems/',OrderItemListView.as_view()),
   path('createorder/',OrderCreatView.as_view()),
   #path('createorderitem/',OrderItemCreatView.as_view())
   path('details/<int:pk>/',OrderDetailView.as_view())
]