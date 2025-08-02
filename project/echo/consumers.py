from channels.generic.websocket import AsyncWebsocketConsumer
import json

class EchoConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        await self.accept()

    async def receive(self, text_data=None, bytes_data=None):
        if text_data is not None:
            print('Message: ', text_data)
            reply_message = input("Reply: ")
            await self.send(text_data=reply_message)


    
    async def disconnect(self, close_code):
        pass