import asyncio
import websockets

connected_clients = set()


async def receive_messages(websocket):
    try:
        async for message in websocket:
            print(f"\nClient says: {message}")
    except websockets.ConnectionClosed:
        print("Client disconnected")


async def send_messages(websocket):
    while True:
        msg = await asyncio.to_thread(input, "Send to client: ")
        await websocket.send(msg)


async def handler(websocket):
    print("Client connected!")
    connected_clients.add(websocket)

    try:
        await asyncio.gather(
            receive_messages(websocket),
            send_messages(websocket)
        )
    finally:
        connected_clients.remove(websocket)
        print("Client disconnected")


async def main():
    server = await websockets.serve(handler, "0.0.0.0", 8765)
    print("WebSocket server running on port 8765...")
    await server.wait_closed()


asyncio.run(main())
