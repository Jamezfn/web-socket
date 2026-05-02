from fastapi import WebSocket

class WebSocketManager:
    def __init__(self):
        self.connected_clients = []

    async def connect(self, websocket: WebSocket):
        client_ip = f"{websocket.client.host}: {websocket.client.port}"
        server_ip = f"{websocket.scope['server'][0]}:{websocket.scope['server'][1]}"
        #connect client
        await websocket.accept()
        print(f"client {client_ip}")

        #add client to list
        self.connected_clients.append(websocket)
        print(f"connected clients: {self.connected_clients}")

        #send welcome message to client
        message = {
            "server": server_ip,
            "content": f"welcome {client_ip}"
        }
        await websocket.send_json(message)

    async def send_message(self, sender: WebSocket, recipient: WebSocket, message: dict):
        message = {
            "server": f"{sender.client.host}:{sender.client.port}",
            "content": message["content"]
        }

        await recipient.send_json(message)

    async def disconnect(self, websocket: WebSocket):
        self.connected_clients.remove(websocket)
        print(f"client {websocket.client.host}: {websocket.client.port} disconnected")
        print(f"connected clients: {self.connected_clients}")