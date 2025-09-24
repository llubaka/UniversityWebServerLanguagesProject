from models.db_models import Bill
from models.dtos import BillRead, BillCreate
from sqlalchemy.orm import Session
from models.mapper import bill_dto_from_model, bill_model_from_create

def get_bill(db: Session, bill_id: int) -> BillRead:
    db_bill = db.query(Bill).filter(Bill.id == bill_id).first()
    return bill_dto_from_model(db_bill) if db_bill else None

def get_bills(db: Session, skip: int = 0, limit: int = 100) -> list[BillRead]:
    db_bills = db.query(Bill).offset(skip).limit(limit).all()
    return [bill_dto_from_model(bill) for bill in db_bills]

def create_bill(db: Session, bill: BillCreate) -> BillRead:
    db_bill = bill_model_from_create(bill)
    db.add(db_bill)
    db.commit()
    db.refresh(db_bill)
    return bill_dto_from_model(db_bill)

def update_bill(db: Session, bill_id: int, bill: BillCreate) -> BillRead:
    db_bill = db.query(Bill).filter(Bill.id == bill_id).first()
    if db_bill:
        db_bill.order_id = bill.order_id
        db_bill.total = bill.total
        db.commit()
        db.refresh(db_bill)
        return bill_dto_from_model(db_bill)
    return None

def delete_bill(db: Session, bill_id: int) -> BillRead:
    db_bill = db.query(Bill).filter(Bill.id == bill_id).first()
    if db_bill:
        db.delete(db_bill)
        db.commit()
        return bill_dto_from_model(db_bill)
    return None
    return db_bill