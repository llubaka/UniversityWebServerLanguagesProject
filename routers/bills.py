from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import engine
from models.dtos import BillRead, BillCreate
from services.bill_service import get_bill, get_bills, create_bill, update_bill, delete_bill
from sqlalchemy.orm import sessionmaker

router = APIRouter(prefix="/bills", tags=["bills"])
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/", response_model=list[BillRead])
def read_bills(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return get_bills(db, skip=skip, limit=limit)

@router.get("/{bill_id}", response_model=BillRead)
def read_bill(bill_id: int, db: Session = Depends(get_db)):
    db_bill = get_bill(db, bill_id)
    if db_bill is None:
        raise HTTPException(status_code=404, detail="Bill not found")
    return db_bill

@router.post("/", response_model=BillRead)
def create_new_bill(bill: BillCreate, db: Session = Depends(get_db)):
    db_bill = create_bill(db, bill)
    return db_bill

@router.put("/{bill_id}", response_model=BillRead)
def update_existing_bill(bill_id: int, bill: BillCreate, db: Session = Depends(get_db)):
    db_bill = update_bill(db, bill_id, bill)
    if db_bill is None:
        raise HTTPException(status_code=404, detail="Bill not found")
    return db_bill

@router.delete("/{bill_id}", response_model=BillRead)
def delete_existing_bill(bill_id: int, db: Session = Depends(get_db)):
    db_bill = delete_bill(db, bill_id)
    if db_bill is None:
        raise HTTPException(status_code=404, detail="Bill not found")
    return db_bill