from typing import List, Optional

from pydantic import BaseModel


class WarehouseCreate(BaseModel):
    warehouse_name: str
    location: str


class PackageResponse(BaseModel):
    id: int
    package_code: str
    weight: float
    warehouse_id: int

    class Config:
        from_attributes = True


class WaybillResponse(BaseModel):
    id: int
    tracking_number: str
    shipping_status: str
    package_id: int

    class Config:
        from_attributes = True


class WarehouseDetailResponse(BaseModel):
    id: int
    warehouse_name: str
    location: str
    packages: List[PackageResponse] = []

    class Config:
        from_attributes = True


class PackageUpdate(BaseModel):
    package_code: Optional[str] = None
    weight: Optional[float] = None
    warehouse_id: Optional[int] = None
