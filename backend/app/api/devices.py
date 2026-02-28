"""Device CRUD endpoints."""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.schemas.device import DeviceCreate, DeviceResponse, DeviceUpdate
from app.schemas.envelope import Envelope, ListEnvelope
from app.services import device_service

router = APIRouter(prefix="/devices", tags=["devices"])


@router.get("")
async def list_devices(
    page: int = 1, size: int = 20, db: AsyncSession = Depends(get_db)
) -> ListEnvelope[DeviceResponse]:
    devices, total = await device_service.list_devices(db, page, size)
    return ListEnvelope(
        data=[DeviceResponse.model_validate(d) for d in devices],
        meta={"page": page, "size": size, "total": total},
        error=None,
    )


@router.post("", status_code=201)
async def create_device(
    data: DeviceCreate, db: AsyncSession = Depends(get_db)
) -> Envelope[DeviceResponse]:
    device = await device_service.create_device(db, data)
    return Envelope(data=DeviceResponse.model_validate(device), error=None)


@router.get("/{device_id}")
async def get_device(
    device_id: int, db: AsyncSession = Depends(get_db)
) -> Envelope[DeviceResponse]:
    device = await device_service.get_device(db, device_id)
    if not device:
        raise HTTPException(status_code=404, detail="Device not found")
    return Envelope(data=DeviceResponse.model_validate(device), error=None)


@router.put("/{device_id}")
async def update_device(
    device_id: int, data: DeviceUpdate, db: AsyncSession = Depends(get_db)
) -> Envelope[DeviceResponse]:
    device = await device_service.update_device(db, device_id, data)
    if not device:
        raise HTTPException(status_code=404, detail="Device not found")
    return Envelope(data=DeviceResponse.model_validate(device), error=None)


@router.delete("/{device_id}", status_code=204)
async def delete_device(device_id: int, db: AsyncSession = Depends(get_db)):
    if not await device_service.delete_device(db, device_id):
        raise HTTPException(status_code=404, detail="Device not found")
