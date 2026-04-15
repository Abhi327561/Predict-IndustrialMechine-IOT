from __future__ import annotations

import asyncio

from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.routers import api_router
from app.services.mock_data import get_live_sensors

from app.services.mqtt_service import mqtt_service

app = FastAPI(title=settings.app_name, version="2.1.0")

@app.on_event("startup")
async def startup_event():
    mqtt_service.start()

@app.on_event("shutdown")
async def shutdown_event():
    mqtt_service.stop()

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origin_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router, prefix=settings.api_prefix)


@app.get("/health")
def health() -> dict:
    return {"status": "healthy", "service": settings.app_name}


@app.websocket("/ws/telemetry")
async def telemetry_socket(websocket: WebSocket) -> None:
    await websocket.accept()
    try:
        while True:
            # Prefer real MQTT data, fallback to mock if empty
            data = mqtt_service.get_latest_telemetry()
            if not data:
                data = get_live_sensors()
            
            await websocket.send_json(data)
            await asyncio.sleep(1.0) # Faster updates
    except WebSocketDisconnect:
        return
