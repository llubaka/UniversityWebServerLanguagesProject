from models.db_models import BillShare
from models.dtos import BillShareRead, BillShareCreate
from sqlalchemy.orm import Session
from models.mapper import bill_share_dto_from_model, bill_share_model_from_create

def get_bill_share(db: Session, bill_share_id: int) -> BillShareRead:
    db_bill_share = db.query(BillShare).filter(BillShare.id == bill_share_id).first()
    return bill_share_dto_from_model(db_bill_share) if db_bill_share else None

def get_bill_shares(db: Session, skip: int = 0, limit: int = 100) -> list[BillShareRead]:
    db_bill_shares = db.query(BillShare).offset(skip).limit(limit).all()
    return [bill_share_dto_from_model(bill_share) for bill_share in db_bill_shares]

def create_bill_share(db: Session, bill_share: BillShareCreate) -> BillShareRead:
    db_bill_share = bill_share_model_from_create(bill_share)
    db.add(db_bill_share)
    db.commit()
    db.refresh(db_bill_share)
    return bill_share_dto_from_model(db_bill_share)

def update_bill_share(db: Session, bill_share_id: int, bill_share: BillShareCreate) -> BillShareRead:
    db_bill_share = db.query(BillShare).filter(BillShare.id == bill_share_id).first()
    if db_bill_share:
        db_bill_share.bill_id = bill_share.bill_id
        db_bill_share.user_id = bill_share.user_id
        db_bill_share.amount = bill_share.amount
        db.commit()
        db.refresh(db_bill_share)
        return bill_share_dto_from_model(db_bill_share)
    return None

def delete_bill_share(db: Session, bill_share_id: int) -> BillShareRead:
    db_bill_share = db.query(BillShare).filter(BillShare.id == bill_share_id).first()
    if db_bill_share:
        db.delete(db_bill_share)
        db.commit()
        return bill_share_dto_from_model(db_bill_share)
    return None
    return db_bill_share