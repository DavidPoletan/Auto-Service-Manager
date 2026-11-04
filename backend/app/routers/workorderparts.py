from fastapi import APIRouter, Depends, HTTPException, status
from typing import List, Optional
from sqlalchemy.orm import Session
from backend.app.database import get_db
from backend.app.schemas.workorderparts import (
    WorkOrderParts,
    WorkOrderPartsCreate,
    WorkOrderPartsUpdate,
    WorkOrderPartsResponse
)
from backend.app.crud.workorderparts import (
    get_workorderparts,
    get_all_workorderparts,
    create_workorderparts,
    update_workorderparts,
    delete_workorderparts as delete_workorderparts_record
)

router = APIRouter()

@router.get("/workorderparts/{workorder_id}", response_model=WorkOrderPartsResponse)
def read_workorderparts(workorder_id: int, db: Session = Depends(get_db)):
    workorderparts = get_workorderparts(db, workorder_id)

    if workorderparts is None:
        raise HTTPException(status_code=404, detail="Record not found")

    return workorderparts


@router.get("/", response_model=List[WorkOrderPartsResponse])
def read_all_workorderparts(first_n: Optional[int] = None, db: Session = Depends(get_db)):
    workorderparts = get_all_workorderparts(db)
    return workorderparts[:first_n] if first_n else workorderparts


@router.post("/workorderparts/{workorder_id}", response_model=WorkOrderParts)
def add_workorderparts(workorderparts: WorkOrderPartsCreate, db: Session = Depends(get_db)):
    return create_workorderparts(db, workorderparts)

@router.put("/workorderparts/{workorder_id}", response_model=WorkOrderParts)
def put_workorderparts(workorder_id: int, workorderparts: WorkOrderPartsUpdate, db: Session = Depends(get_db)):
    updated_workorderparts = update_workorderparts(db, workorder_id, workorderparts)

    if updated_workorderparts is None:
        raise HTTPException(status_code=404, detail="Record not found")


@router.delete("/workorderparts/{workorder_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_workorderparts(workorder_id: int, db: Session = Depends(get_db)) -> None:
    deleted = delete_workorderparts_record(db, workorder_id)

    if not deleted:
        raise HTTPException(status_code=404, detail="Record not found")