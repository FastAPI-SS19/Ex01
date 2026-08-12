from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session, selectinload

from models import Package, Warehouse, Waybill


def create_warehouse(db: Session, warehouse_data):
    warehouse = Warehouse(**warehouse_data.dict())
    try:
        db.add(warehouse)
        db.commit()
        db.refresh(warehouse)
        return warehouse
    except SQLAlchemyError:
        db.rollback()
        raise


def get_warehouse(db: Session, warehouse_id: int):
    stmt = select(Warehouse).options(selectinload(Warehouse.packages)).where(Warehouse.id == warehouse_id)
    result = db.execute(stmt).scalars().first()
    return result


def update_package(db: Session, package_id: int, package_data):
    package = db.get(Package, package_id)
    if package is None:
        return None

    update_data = package_data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(package, key, value)

    try:
        db.commit()
        db.refresh(package)
        return package
    except SQLAlchemyError:
        db.rollback()
        raise


def delete_waybill(db: Session, waybill_id: int):
    waybill = db.get(Waybill, waybill_id)
    if waybill is None:
        return None

    try:
        db.delete(waybill)
        db.commit()
        return waybill
    except SQLAlchemyError:
        db.rollback()
        raise
