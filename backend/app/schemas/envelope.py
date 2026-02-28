"""Standard API response envelope."""

from typing import Any, Generic, TypeVar

from pydantic import BaseModel

T = TypeVar("T")


class ErrorDetail(BaseModel):
    code: str
    message: str


class Envelope(BaseModel, Generic[T]):
    data: T | None = None
    meta: dict[str, Any] | None = None
    error: ErrorDetail | None = None


class ListEnvelope(BaseModel, Generic[T]):
    data: list[T]
    meta: dict[str, Any] | None = None
    error: ErrorDetail | None = None
