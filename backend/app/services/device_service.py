"""Device business logic."""

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.device import Device
from app.schemas.device import DeviceCreate, DeviceUpdate


async def list_devices(
    db: AsyncSession, page: int = 1, size: int = 20
) -> tuple[list[Device], int]:
    total_result = await db.execute(select(func.count(Device.id)))
    total = total_result.scalar_one()
    result = await db.execute(
        select(Device).offset((page - 1) * size).limit(size)
    )
    return list(result.scalars().all()), total


async def get_device(db: AsyncSession, device_id: int) -> Device | None:
    return await db.get(Device, device_id)


async def create_device(db: AsyncSession, data: DeviceCreate) -> Device:
    device = Device(**data.model_dump())
    db.add(device)
    await db.commit()
    await db.refresh(device)
    return device


async def update_device(
    db: AsyncSession, device_id: int, data: DeviceUpdate
) -> Device | None:
    device = await db.get(Device, device_id)
    if not device:
        return None
    for key, value in data.model_dump(exclude_unset=True).items():
        setattr(device, key, value)
    await db.commit()
    await db.refresh(device)
    return device


async def delete_device(db: AsyncSession, device_id: int) -> bool:
    device = await db.get(Device, device_id)
    if not device:
        return False
    await db.delete(device)
    await db.commit()
    return True
