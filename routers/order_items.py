from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import engine
from models.dtos import OrderItemRead, OrderItemCreate
from services.order_item_service import get_order_item, get_order_items, create_order_item, update_order_item, delete_order_item
from sqlalchemy.orm import sessionmaker

router = APIRouter(prefix="/order-items", tags=["order_items"])
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/", response_model=list[OrderItemRead])
def read_order_items(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return get_order_items(db, skip=skip, limit=limit)

@router.get("/{order_item_id}", response_model=OrderItemRead)
def read_order_item(order_item_id: int, db: Session = Depends(get_db)):
    db_order_item = get_order_item(db, order_item_id)
    if db_order_item is None:
        raise HTTPException(status_code=404, detail="OrderItem not found")
    return db_order_item

@router.post("/", response_model=OrderItemRead)
def create_new_order_item(order_item: OrderItemCreate, db: Session = Depends(get_db)):
    db_order_item = create_order_item(db, order_item)
    return db_order_item

@router.put("/{order_item_id}", response_model=OrderItemRead)
def update_existing_order_item(order_item_id: int, order_item: OrderItemCreate, db: Session = Depends(get_db)):
    db_order_item = update_order_item(db, order_item_id, order_item)
    if db_order_item is None:
        raise HTTPException(status_code=404, detail="OrderItem not found")
    return db_order_item

@router.delete("/{order_item_id}", response_model=OrderItemRead)
def delete_existing_order_item(order_item_id: int, db: Session = Depends(get_db)):
    db_order_item = delete_order_item(db, order_item_id)
    if db_order_item is None:
        raise HTTPException(status_code=404, detail="OrderItem not found")
    return db_order_item