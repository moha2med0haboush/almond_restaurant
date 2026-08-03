from rest_framework import serializers
from meal.serializers import MealSerializer
from .models import Order , OrderItem
from meal.models import Meal
from asgiref.sync import async_to_sync
from channels.layers import get_channel_layer

class OrderItemSerializer(serializers.ModelSerializer):
    meal = MealSerializer(read_only=True)
    meal_id = serializers.IntegerField(write_only=True)

    class Meta:
        model = OrderItem
        fields = ('id', 'meal', 'meal_id', 'quantity')



class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True)
    total_price = serializers.SerializerMethodField()

    class Meta:
        model = Order
        fields = (
            'id',
            'location',
            'phone',
            'name',
            'total_price',
            'created_at',
            'items',
            'state',
            'note'
        )

    def get_total_price(self, obj):
        return sum(
            item.meal.price * item.quantity
            for item in obj.items.all()
        )

    def create(self, validated_data):
        items_data = validated_data.pop('items')
        order = Order.objects.create(**validated_data)

        for item in items_data:
            OrderItem.objects.create(
                order=order,
                meal_id=item['meal_id'],
                quantity=item['quantity']
            )

        channel_layer = get_channel_layer()
        async_to_sync(channel_layer.group_send)(
            'orders',
            {
                'type': 'order_created',
                'order': OrderSerializer(order).data
            }
        )

        return order
