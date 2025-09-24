from models.db_models import Bill
from models.dtos import BillRead, BillCreate
from sqlalchemy.orm import Session

# CRUD функции за Bill

def get_bill(db: Session, bill_id: int):
    return db.query(Bill).filter(Bill.id == bill_id).first()

def get_bills(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Bill).offset(skip).limit(limit).all()

def create_bill(db: Session, bill: BillCreate):
    db_bill = Bill(
        order_id=bill.order_id,
        total=bill.total
    )
    db.add(db_bill)
    db.commit()
    db.refresh(db_bill)
    return db_bill

def update_bill(db: Session, bill_id: int, bill: BillCreate):
    db_bill = get_bill(db, bill_id)
    if db_bill:
        db_bill.order_id = bill.order_id
        db_bill.total = bill.total
        db.commit()
        db.refresh(db_bill)
    return db_bill

def delete_bill(db: Session, bill_id: int):
    db_bill = get_bill(db, bill_id)
    if db_bill:
        db.delete(db_bill)
        db.commit()
    return db_bill