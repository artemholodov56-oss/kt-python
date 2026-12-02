from fastapi import WebSocket
import asyncio
import random

async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    try:
        while True:
            await asyncio.sleep(2)
            fake_rate = round(random.uniform(90, 95), 2)
            
            await websocket.send_json({
                "pair": "USD/RUB",
                "new_rate": fake_rate
            })
    except Exception as e:
        print(f"WS Error: {e}")
    finally:
        await websocket.close()