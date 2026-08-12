from fastapi import Depends, FastAPI, HTTPException, status
from sqlalchemy.orm import Session

from database import get_db
from schemas import PackageUpdate, WarehouseCreate, WarehouseDetailResponse
from service import create_warehouse, delete_waybill, get_warehouse, update_package

app = FastAPI()


@app.post("/warehouses", response_model=WarehouseDetailResponse, status_code=status.HTTP_201_CREATED)
def create_warehouse_endpoint(warehouse_in: WarehouseCreate, db: Session = Depends(get_db)):
    try:
        warehouse = create_warehouse(db, warehouse_in)
        return warehouse
    except Exception as exc:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(exc))


@app.get("/warehouses/{warehouse_id}", response_model=WarehouseDetailResponse)
def read_warehouse(warehouse_id: int, db: Session = Depends(get_db)):
    warehouse = get_warehouse(db, warehouse_id)
    if warehouse is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Warehouse not found")
    return warehouse


@app.patch("/packages/{package_id}")
def patch_package(package_id: int, package_in: PackageUpdate, db: Session = Depends(get_db)):
    package = update_package(db, package_id, package_in)
    if package is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Package not found")
    return {"message": "Package updated successfully", "package_id": package.id}


@app.delete("/waybills/{waybill_id}")
def delete_waybill_endpoint(waybill_id: int, db: Session = Depends(get_db)):
    waybill = delete_waybill(db, waybill_id)
    if waybill is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Waybill not found")
    return {"message": "Waybill deleted successfully", "waybill_id": waybill_id}
