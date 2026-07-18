from fastapi import HTTPException
from sqlalchemy.orm import Session

import models
import schemas



def create_warehouse(db: Session, warehouse: schemas.WarehouseCreate):
    try:
        new_warehouse = models.Warehouse(**warehouse.model_dump())

        db.add(new_warehouse)
        db.commit()
        db.refresh(new_warehouse)

        return new_warehouse

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Không thể tạo nhà kho"
        )



def get_warehouse_detail(db: Session, warehouse_id: int):
    warehouse = (
        db.query(models.Warehouse)
        .filter(models.Warehouse.id == warehouse_id)
        .first()
    )

    if not warehouse:
        raise HTTPException(
            status_code=404,
            detail="Không tìm thấy nhà kho"
        )

    return warehouse




def update_package(
    db: Session,
    package_id: int,
    package: schemas.PackageUpdate
):
    package_db = (
        db.query(models.Package)
        .filter(models.Package.id == package_id)
        .first()
    )

    if not package_db:
        raise HTTPException(
            status_code=404,
            detail="Không tìm thấy kiện hàng"
        )

    update_data = package.model_dump(exclude_unset=True)

    try:
        for key, value in update_data.items():
            setattr(package_db, key, value)

        db.commit()
        db.refresh(package_db)

        return package_db

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Cập nhật thất bại"
        )



def delete_waybill(
    db: Session,
    waybill_id: int
):
    waybill = (
        db.query(models.Waybill)
        .filter(models.Waybill.id == waybill_id)
        .first()
    )

    if not waybill:
        raise HTTPException(
            status_code=404,
            detail="Không tìm thấy vận đơn"
        )

    try:
        db.delete(waybill)
        db.commit()

        return {
            "message": "Xóa vận đơn thành công"
        }

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Xóa thất bại"
        )