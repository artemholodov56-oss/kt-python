from fastapi import FastAPI, WebSocket
from fastapi.middleware.cors import CORSMiddleware
from ariadne.asgi import GraphQL
from starlette.routing import Router, WebSocketRoute

from app.routes.currency import router as currency_router
from app.graphql.schema import schema
from app.websocket.handler import websocket_endpoint

# Создаем отдельный роутер для WebSocket
ws_router = Router(routes=[
    WebSocketRoute("/ws", endpoint=websocket_endpoint)
])

app = FastAPI(title="Portfolio Currency API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Подключаем REST
app.include_router(currency_router, prefix="/api", tags=["REST"])

# Подключаем WebSocket через Starlette Router (самый надежный способ)
app.router.routes.extend(ws_router.routes)

# Подключаем GraphQL
app.mount("/graphql", GraphQL(schema, debug=True))

@app.get("/")
def root():
    return {"message": "Server is running"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", reload=True)