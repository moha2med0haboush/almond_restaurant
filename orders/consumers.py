import json
from channels.generic.websocket import AsyncWebsocketConsumer

class OrderConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.group_name = 'orders'  # مجموعة مشتركة لكل المستخدمين

        # الانضمام للمجموعة
        await self.channel_layer.group_add(
            self.group_name,
            self.channel_name
        )

        await self.accept()

    async def disconnect(self, close_code):
        # الخروج من المجموعة
        await self.channel_layer.group_discard(
            self.group_name,
            self.channel_name
        )

    # استقبال رسالة من المجموعة
    async def order_created(self, event):
        # event['order'] تحتوي على البيانات
        await self.send(text_data=json.dumps(event['order']))
