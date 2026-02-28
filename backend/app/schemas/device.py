"""Pydantic schemas for Device."""

from datetime import datetime

from pydantic import BaseModel


class DeviceCreate(BaseModel):
    name: str
    device_type: str
    location: str | None = None


class DeviceUpdate(BaseModel):
    name: str | None = None
    device_type: str | None = None
    status: str | None = None
    location: str | None = None


class DeviceResponse(BaseModel):
    id: int
    name: str
    device_type: str
    status: str
    location: str | None
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class DeviceList(BaseModel):
    data: list[DeviceResponse]
    total: int
