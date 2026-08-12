from sqlalchemy import Column, Float, ForeignKey, Integer, String
from sqlalchemy.orm import DeclarativeBase, relationship


class Base(DeclarativeBase):
    pass


class Warehouse(Base):
    __tablename__ = "warehouses"

    id = Column(Integer, primary_key=True, index=True)
    warehouse_name = Column(String(255), nullable=False)
    location = Column(String(255), nullable=False)

    packages = relationship(
        "Package",
        back_populates="warehouse",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )


class Package(Base):
    __tablename__ = "packages"

    id = Column(Integer, primary_key=True, index=True)
    package_code = Column(String(255), nullable=False, unique=True, index=True)
    weight = Column(Float, nullable=False)
    warehouse_id = Column(Integer, ForeignKey("warehouses.id", ondelete="CASCADE"), nullable=False)

    warehouse = relationship("Warehouse", back_populates="packages")
    waybill = relationship(
        "Waybill",
        back_populates="package",
        uselist=False,
        cascade="all, delete-orphan",
        passive_deletes=True,
    )


class Waybill(Base):
    __tablename__ = "waybills"

    id = Column(Integer, primary_key=True, index=True)
    tracking_number = Column(String(255), nullable=False, unique=True, index=True)
    shipping_status = Column(String(255), nullable=False)
    package_id = Column(Integer, ForeignKey("packages.id", ondelete="CASCADE"), nullable=False, unique=True)

    package = relationship("Package", back_populates="waybill")
