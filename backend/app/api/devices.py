"""Device CRUD endpoints."""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.schemas.device import DeviceCreate, DeviceList, DeviceResponse, DeviceUpdate
from app.services import device_service

router = APIRouter(prefix="/devices", tags=["devices"])


@router.get("", response_model=DeviceList)
async def list_devices(
    page: int = 1, size: int = 20, db: AsyncSession = Depends(get_db)
):
    devices, total = await device_service.list_devices(db, page, size)
    return DeviceList(
        data=[DeviceResponse.model_validate(d) for d in devices], total=total
    )


@router.post("", response_model=DeviceResponse, status_code=201)
async def create_device(data: DeviceCreate, db: AsyncSession = Depends(get_db)):
    return await device_service.create_device(db, data)


@router.get("/{device_id}", response_model=DeviceResponse)
async def get_device(device_id: int, db: AsyncSession = Depends(get_db)):
    device = await device_service.get_device(db, device_id)
    if not device:
        raise HTTPException(status_code=404, detail="Device not found")
    return device


@router.put("/{device_id}", response_model=DeviceResponse)
async def update_device(
    device_id: int, data: DeviceUpdate, db: AsyncSession = Depends(get_db)
):
    device = await device_service.update_device(db, device_id, data)
    if not device:
        raise HTTPException(status_code=404, detail="Device not found")
    return device


@router.delete("/{device_id}", status_code=204)
async def delete_device(device_id: int, db: AsyncSession = Depends(get_db)):
    if not await device_service.delete_device(db, device_id):
        raise HTTPException(status_code=404, detail="Device not found")
