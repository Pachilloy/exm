from datetime import date
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class VehicleBase(BaseModel):
    brand: str = Field(min_length=1, max_length=100)
    model: str = Field(min_length=1, max_length=100)
    plate_number: str = Field(min_length=1, max_length=20)
    capacity_tons: float = Field(gt=0)
    status: str = Field(min_length=1, max_length=50)


class VehicleCreate(VehicleBase):
    pass


class VehicleUpdate(VehicleBase):
    pass


class VehicleRead(VehicleBase):
    id: int

    model_config = ConfigDict(from_attributes=True)


class OrderBase(BaseModel):
    cargo_name: str = Field(min_length=1, max_length=150)
    weight_tons: float = Field(gt=0)
    departure_point: str = Field(min_length=1, max_length=150)
    destination_point: str = Field(min_length=1, max_length=150)
    delivery_date: date
    status: str = Field(min_length=1, max_length=50)
    vehicle_id: Optional[int] = None


class OrderCreate(OrderBase):
    pass


class OrderUpdate(OrderBase):
    pass


class OrderRead(OrderBase):
    id: int
    vehicle: Optional[VehicleRead] = None

    model_config = ConfigDict(from_attributes=True)
