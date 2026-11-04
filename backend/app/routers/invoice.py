from fastapi import APIRouter, Depends, HTTPException, status
from typing import List, Optional
from sqlalchemy.orm import Session
from backend.app.database import get_db
from backend.app.schemas.invoice import Invoice, InvoiceCreate
from backend.app.crud.invoice import (
    get_invoice,
    get_all_invoices,
    create_invoice,
    update_invoice,
    delete_invoice as delete_invoice_record
)

router = APIRouter()

@router.get("/invoice/{id}", response_model=Invoice)
def read_invoice(id: int, db: Session = Depends(get_db)):
    invoice = get_invoice(db, id)

    if invoice is None:
        raise HTTPException(status_code=404, detail="Invoice not found")
        
    return invoice


@router.get("/", response_model=List[Invoice])
def read_invoices(first_n: Optional[int] = None, db: Session = Depends(get_db)):
    invoices = get_all_invoices(db)
    return invoices[:first_n] if first_n else invoices


@router.post("/invoice/{id}", response_model=Invoice)
def add_invoice(invoice: InvoiceCreate, db: Session = Depends(get_db)):
    return create_invoice(db, invoice)


@router.delete("/invoice/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_invoice(id: int, db: Session = Depends(get_db)) -> None:
    deleted = delete_invoice_record(db, id)

    if not deleted:
        raise HTTPException(status_code=404, detail="Invoice not found")