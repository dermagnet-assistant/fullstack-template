"""API router registration."""

from fastapi import APIRouter

from app.api.devices import router as devices_router
from app.api.ws import router as ws_router

api_router = APIRouter()
api_router.include_router(devices_router)
api_router.include_router(ws_router)
