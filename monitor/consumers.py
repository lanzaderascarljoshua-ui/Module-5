import json
import random
from channels.generic.websocket import AsyncWebsocketConsumer

class SensorConsumer(AsyncWebsocketConsumer):

    async def connect(self):
        await self.accept()

    async def disconnect(self, close_code):
        pass

    async def receive(self, text_data):
        data = json.loads(text_data)

        temp = data['temperature']
        humidity = data['humidity']

        # Simple AI logic
        if temp > 35 or humidity < 30:
            status = "Critical"
        elif temp > 30:
            status = "Warning"
        else:
            status = "Healthy"

        await self.send(text_data=json.dumps({
            'temperature': temp,
            'humidity': humidity,
            'status': status
        }))