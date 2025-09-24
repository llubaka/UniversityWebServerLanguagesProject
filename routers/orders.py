from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import engine
from models.dtos import OrderRead, OrderCreate
from services.order_service import get_order, get_orders, create_order, update_order, delete_order
from sqlalchemy.orm import sessionmaker

router = APIRouter(prefix="/orders", tags=["orders"])
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/", response_model=list[OrderRead])
def read_orders(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return get_orders(db, skip=skip, limit=limit)

@router.get("/{order_id}", response_model=OrderRead)
def read_order(order_id: int, db: Session = Depends(get_db)):
    db_order = get_order(db, order_id)
    if db_order is None:
        raise HTTPException(status_code=404, detail="Order not found")
    return db_order

@router.post("/", response_model=OrderRead)
def create_new_order(order: OrderCreate, db: Session = Depends(get_db)):
    db_order = create_order(db, order)
    return db_order

@router.put("/{order_id}", response_model=OrderRead)
def update_existing_order(order_id: int, order: OrderCreate, db: Session = Depends(get_db)):
    db_order = update_order(db, order_id, order)
    if db_order is None:
        raise HTTPException(status_code=404, detail="Order not found")
    return db_order

@router.delete("/{order_id}", response_model=OrderRead)
def delete_existing_order(order_id: int, db: Session = Depends(get_db)):
    db_order = delete_order(db, order_id)
    if db_order is None:
        raise HTTPException(status_code=404, detail="Order not found")
    return db_order