import asyncio
import websockets
import base64
from pathlib import Path


async def receive_messages(websocket):
    try:
        async for message in websocket:
            if message.startswith("IMG:"):
                image_data = base64.b64decode(message[4:])
                Path("received_from_client.jpg").write_bytes(image_data)
                print("\n📥 Image received from client → saved as received_from_client.jpg")
            else:
                print(f"\nClient says: {message}")

    except websockets.ConnectionClosed:
        print("Client disconnected")


async def send_messages(websocket):
    while True:
        msg = await asyncio.to_thread(
            input,
            "Type message OR image path: "
        )

        # If file exists → send as image
        if Path(msg).exists():
            image_bytes = Path(msg).read_bytes()
            encoded = base64.b64encode(image_bytes).decode("utf-8")
            await websocket.send("IMG:" + encoded)
            print("📤 Image sent to client")
        else:
            await websocket.send(msg)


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
