from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.templating import Jinja2Templates
from fastapi.requests import Request

from manager import WebSocketManager
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Starting up...")
    yield
    print("Shutting down...")

app = FastAPI(lifespan=lifespan)

templates = Jinja2Templates(
    directory="templates"
)

manager = WebSocketManager()

@app.get('/')
async def root(request: Request):
    return templates.TemplateResponse(
        request,
        'index.html',
    )

@app.websocket('/ws')
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket=websocket)

    while True:
        try:
            message = await websocket.receive_json()
            print(f"Recieved message: {message}")

            for client in manager.connected_clients:
                await manager.send_message(websocket, client, message)
        except WebSocketDisconnect:
            await manager.disconnect(websocket)