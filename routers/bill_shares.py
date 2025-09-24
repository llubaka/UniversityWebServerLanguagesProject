from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import engine
from models.dtos import BillShareRead, BillShareCreate
from services.bill_share_service import get_bill_share, get_bill_shares, create_bill_share, update_bill_share, delete_bill_share
from sqlalchemy.orm import sessionmaker

router = APIRouter(prefix="/bill-shares", tags=["bill_shares"])
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/", response_model=list[BillShareRead])
def read_bill_shares(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return get_bill_shares(db, skip=skip, limit=limit)

@router.get("/{bill_share_id}", response_model=BillShareRead)
def read_bill_share(bill_share_id: int, db: Session = Depends(get_db)):
    db_bill_share = get_bill_share(db, bill_share_id)
    if db_bill_share is None:
        raise HTTPException(status_code=404, detail="BillShare not found")
    return db_bill_share

@router.post("/", response_model=BillShareRead)
def create_new_bill_share(bill_share: BillShareCreate, db: Session = Depends(get_db)):
    db_bill_share = create_bill_share(db, bill_share)
    return db_bill_share

@router.put("/{bill_share_id}", response_model=BillShareRead)
def update_existing_bill_share(bill_share_id: int, bill_share: BillShareCreate, db: Session = Depends(get_db)):
    db_bill_share = update_bill_share(db, bill_share_id, bill_share)
    if db_bill_share is None:
        raise HTTPException(status_code=404, detail="BillShare not found")
    return db_bill_share

@router.delete("/{bill_share_id}", response_model=BillShareRead)
def delete_existing_bill_share(bill_share_id: int, db: Session = Depends(get_db)):
    db_bill_share = delete_bill_share(db, bill_share_id)
    if db_bill_share is None:
        raise HTTPException(status_code=404, detail="BillShare not found")
    return db_bill_share