from models.db_models import Order
from models.dtos import OrderRead, OrderCreate
from sqlalchemy.orm import Session

# CRUD функции за Order

def get_order(db: Session, order_id: int):
    return db.query(Order).filter(Order.id == order_id).first()

def get_orders(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Order).offset(skip).limit(limit).all()

def create_order(db: Session, order: OrderCreate):
    db_order = Order(
        user_id=order.user_id,
        table_id=order.table_id,
        created_at=order.created_at
    )
    db.add(db_order)
    db.commit()
    db.refresh(db_order)
    return db_order

def update_order(db: Session, order_id: int, order: OrderCreate):
    db_order = get_order(db, order_id)
    if db_order:
        db_order.user_id = order.user_id
        db_order.table_id = order.table_id
        db_order.created_at = order.created_at
        db.commit()
        db.refresh(db_order)
    return db_order

def delete_order(db: Session, order_id: int):
    db_order = get_order(db, order_id)
    if db_order:
        db.delete(db_order)
        db.commit()
    return db_order