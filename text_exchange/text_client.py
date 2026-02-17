import asyncio
import websockets
 
 
async def send_messages(websocket):
    while True:
        msg = await asyncio.to_thread(input, "Send to server: ")
        await websocket.send(msg)
 
 
async def receive_messages(websocket):
    try:
        async for message in websocket:
            print(f"\nServer says: {message}")
    except websockets.ConnectionClosed:
        print("Server disconnected")
 
 
async def chat():
    uri = "ws://<RECV_IP_ADDRESS>:<PORT_NO>"
 
    async with websockets.connect(uri) as websocket:
        print("Connected to server!")
 
        await asyncio.gather(
            send_messages(websocket),
            receive_messages(websocket)
        )
 
 
asyncio.run(chat())