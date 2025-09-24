from models.db_models import Order
from models.dtos import OrderRead, OrderCreate
from sqlalchemy.orm import Session
from models.mapper import order_dto_from_model, order_model_from_create

def get_order(db: Session, order_id: int) -> OrderRead:
    db_order = db.query(Order).filter(Order.id == order_id).first()
    return order_dto_from_model(db_order) if db_order else None

def get_orders(db: Session, skip: int = 0, limit: int = 100) -> list[OrderRead]:
    db_orders = db.query(Order).offset(skip).limit(limit).all()
    return [order_dto_from_model(order) for order in db_orders]

def create_order(db: Session, order: OrderCreate) -> OrderRead:
    db_order = order_model_from_create(order)
    db.add(db_order)
    db.commit()
    db.refresh(db_order)
    return order_dto_from_model(db_order)

def update_order(db: Session, order_id: int, order: OrderCreate) -> OrderRead:
    db_order = db.query(Order).filter(Order.id == order_id).first()
    if db_order:
        db_order.user_id = order.user_id
        db_order.table_id = order.table_id
        db_order.created_at = order.created_at
        db.commit()
        db.refresh(db_order)
        return order_dto_from_model(db_order)
    return None

def delete_order(db: Session, order_id: int) -> OrderRead:
    db_order = db.query(Order).filter(Order.id == order_id).first()
    if db_order:
        db.delete(db_order)
        db.commit()
        return order_dto_from_model(db_order)
    return None