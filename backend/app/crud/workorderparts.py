from sqlalchemy.orm import Session
from backend.app.models.workorderparts import WorkOrderParts
from backend.app.schemas.workorderparts import (
    WorkOrderPartsCreate, 
    WorkOrderPartsUpdate, 
    WorkOrderPartsResponse
)

def get_workorderparts(db: Session, workorder_id: int):
    return db.get(WorkOrderPartsResponse, workorder_id)


def get_all_workorderparts(db: Session):
    return db.get(WorkOrderPartsResponse).all()


def create_workorderparts(db: Session, workorderparts: WorkOrderPartsCreate):
    db_workorderparts = WorkOrderParts(
        workorder_id=workorderparts.workorder_id,
        part_id=workorderparts.part_id,
        quantity=workorderparts.quantity
    )

    db.add(db_workorderparts)
    db.commit()
    db.refresh(db_workorderparts)

    return db_workorderparts


def update_workorderparts(db: Session, workorder_id: int, workorderparts: WorkOrderPartsUpdate):
    db_workorderparts = db.get(WorkOrderParts, workorder_id)

    if db_workorderparts is None:
        return None

    for field, value in workorderparts.model_dump(exclude_unset=True, exclude={"updated_at"}).items():
        setattr(db_workorderparts, field, value)

    db.commit()
    db.refresh(db_workorderparts)

    return db_workorderparts


def delete_workorderparts(db: Session, workorder_id: int):
    db_workorderparts = db.get(WorkOrderParts, id)

    if db_workorderparts is None:
        return False

    db.delete(db_workorderparts)
    db.commit()

    return True