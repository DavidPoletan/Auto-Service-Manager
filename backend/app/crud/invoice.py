from sqlalchemy.orm import Session
from backend.app.models.invoice import Invoice
from backend.app.schemas.invoice import InvoiceCreate, InvoiceUpdate

def get_invoice(db: Session, id: int):
    return db.get(Invoice, id)


def get_all_invoices(db: Session):
    return db.get(Invoice).all()


def create_invoice(db: Session, invoice: InvoiceCreate):
    db_invoice = Invoice(
        workorder_id=invoice.workorder_id,
        issue_date=invoice.issue_date,
        total_price=invoice.total_price,
        payment_staatus=invoice.payment_status,
        payment_method=invoice.payment_method
    )

    db.add(db_invoice)
    db.commit()
    db.refresh(db_invoice)

    return db_invoice


def delete_invoice(db: Session, id: int):
    db_invoice = db.get(Invoice, id)

    if db_invoice is None:
        return False

    db.delete(db_invoice)
    db.commit()

    return True