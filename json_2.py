import asyncio
import websockets
import base64
import json
from pathlib import Path
 
 
async def receive_messages(websocket):
    try:
        async for message in websocket:
            data = json.loads(message)
            print('\n')
            print('='*20)
            print('\nINCOMING DATA\n')
            print(data)
            if data["type"] == "text":
                print(f"\nServer says: {data['message']}")
 
            elif data["type"] == "image":
                image_bytes = base64.b64decode(data["data"])
                Path(f"client_received_{data['filename']}").write_bytes(image_bytes)
                print(f"\n📥 Image received → saved as client_received_{data['filename']}")
 
    except websockets.ConnectionClosed:
        print("Server disconnected")
 
 
async def send_messages(websocket):
    while True:
        msg = await asyncio.to_thread(input, "Type message OR image path: ")
 
        if Path(msg).exists():
            image_bytes = Path(msg).read_bytes()
            encoded = base64.b64encode(image_bytes).decode()
 
            payload = {
                "type": "image",
                "filename": Path(msg).name,
                "data": encoded
            }
            print('\n')
            print('='*20)
            print('\nOUTGOING DATA')
            print(payload)
 
        else:
            payload = {
                "type": "text",
                "message": msg
            }
            print('\n')
            print('='*20)
            print('\nOUTGOING DATA')
            print(payload)
 
        await websocket.send(json.dumps(payload))
 
 
async def chat():
    uri = "ws://<RECV_IP_ADD>:<PORT>"
 
    async with websockets.connect(uri) as websocket:
        print("Connected to server!")
 
        await asyncio.gather(
            send_messages(websocket),
            receive_messages(websocket)
        )
 
 
asyncio.run(chat())