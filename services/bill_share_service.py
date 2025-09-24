from models.db_models import BillShare
from models.dtos import BillShareRead, BillShareCreate
from sqlalchemy.orm import Session

# CRUD функции за BillShare

def get_bill_share(db: Session, bill_share_id: int):
    return db.query(BillShare).filter(BillShare.id == bill_share_id).first()

def get_bill_shares(db: Session, skip: int = 0, limit: int = 100):
    return db.query(BillShare).offset(skip).limit(limit).all()

def create_bill_share(db: Session, bill_share: BillShareCreate):
    db_bill_share = BillShare(
        bill_id=bill_share.bill_id,
        user_id=bill_share.user_id,
        amount=bill_share.amount
    )
    db.add(db_bill_share)
    db.commit()
    db.refresh(db_bill_share)
    return db_bill_share

def update_bill_share(db: Session, bill_share_id: int, bill_share: BillShareCreate):
    db_bill_share = get_bill_share(db, bill_share_id)
    if db_bill_share:
        db_bill_share.bill_id = bill_share.bill_id
        db_bill_share.user_id = bill_share.user_id
        db_bill_share.amount = bill_share.amount
        db.commit()
        db.refresh(db_bill_share)
    return db_bill_share

def delete_bill_share(db: Session, bill_share_id: int):
    db_bill_share = get_bill_share(db, bill_share_id)
    if db_bill_share:
        db.delete(db_bill_share)
        db.commit()
    return db_bill_share