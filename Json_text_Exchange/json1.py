import asyncio
import websockets
import base64
import json
from pathlib import Path


async def receive_messages(websocket):
    try:
        async for message in websocket:
            data = json.loads(message)
            print("incoming data \n")
            print(data)

            if data["type"] == "text":
                print(f"\nClient says: {data['message']}")

            elif data["type"] == "image":
                image_bytes = base64.b64decode(data["data"])
                Path(f"server_received_{data['filename']}").write_bytes(image_bytes)
                print(f"\n📥 Image received → saved as server_received_{data['filename']}")

    except websockets.ConnectionClosed:
        print("Client disconnected")


async def send_messages(websocket):
    while True:
        msg = await asyncio.to_thread(input, "Type message OR image path: ")

        # If file exists → send image JSON
        if Path(msg).exists():
            image_bytes = Path(msg).read_bytes()
            encoded = base64.b64encode(image_bytes).decode()

            payload = {
                "type": "image",
                "filename": Path(msg).name,
                "data": encoded
            }

            print(payload)

        else:
            payload = {
                "type": "text",
                "message": msg
            }
            print(payload)

        await websocket.send(json.dumps(payload))


async def handler(websocket):
    print("Client connected!")

    await asyncio.gather(
        receive_messages(websocket),
        send_messages(websocket)
    )


async def main():
    server = await websockets.serve(handler, "0.0.0.0", 8765)
    print("WebSocket server running on port 8765...")
    await server.wait_closed()


asyncio.run(main())
