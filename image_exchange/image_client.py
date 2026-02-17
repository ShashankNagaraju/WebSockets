import asyncio
import websockets
import base64
from pathlib import Path
 
 
async def receive_messages(websocket):
    try:
        async for message in websocket:
            if message.startswith("IMG:"):
                image_data = base64.b64decode(message[4:])
                Path("received_from_server.jpg").write_bytes(image_data)
                print("\n📥 Image received from server → saved as received_from_server.jpg")
            else:
                print(f"\nServer says: {message}")
 
    except websockets.ConnectionClosed:
        print("Server disconnected")
 
 
async def send_messages(websocket):
    while True:
        msg = await asyncio.to_thread(
            input,
            "Type message OR image path: "
        )
 
        if Path(msg).exists():
            image_bytes = Path(msg).read_bytes()
            encoded = base64.b64encode(image_bytes).decode("utf-8")
            await websocket.send("IMG:" + encoded)
            print("📤 Image sent to server")
        else:
            await websocket.send(msg)
 
 
async def chat():
    uri = "ws://<RECV_IP_ADD>:<PORT_NO>"
 
    async with websockets.connect(uri) as websocket:
        print("Connected to server!")
 
        await asyncio.gather(
            send_messages(websocket),
            receive_messages(websocket)
        )
 
 
asyncio.run(chat())