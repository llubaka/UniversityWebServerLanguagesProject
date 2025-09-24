from models.db_models import OrderItem
from models.dtos import OrderItemRead, OrderItemCreate
from sqlalchemy.orm import Session
from models.mapper import order_item_dto_from_model, order_item_model_from_create

def get_order_item(db: Session, order_item_id: int) -> OrderItemRead:
    db_order_item = db.query(OrderItem).filter(OrderItem.id == order_item_id).first()
    return order_item_dto_from_model(db_order_item) if db_order_item else None

def get_order_items(db: Session, skip: int = 0, limit: int = 100) -> list[OrderItemRead]:
    db_order_items = db.query(OrderItem).offset(skip).limit(limit).all()
    return [order_item_dto_from_model(order_item) for order_item in db_order_items]

def create_order_item(db: Session, order_item: OrderItemCreate) -> OrderItemRead:
    db_order_item = order_item_model_from_create(order_item)
    db.add(db_order_item)
    db.commit()
    db.refresh(db_order_item)
    return order_item_dto_from_model(db_order_item)

def update_order_item(db: Session, order_item_id: int, order_item: OrderItemCreate) -> OrderItemRead:
    db_order_item = db.query(OrderItem).filter(OrderItem.id == order_item_id).first()
    if db_order_item:
        db_order_item.order_id = order_item.order_id
        db_order_item.product_id = order_item.product_id
        db_order_item.quantity = order_item.quantity
        db.commit()
        db.refresh(db_order_item)
        return order_item_dto_from_model(db_order_item)
    return None

def delete_order_item(db: Session, order_item_id: int) -> OrderItemRead:
    db_order_item = db.query(OrderItem).filter(OrderItem.id == order_item_id).first()
    if db_order_item:
        db.delete(db_order_item)
        db.commit()
        return order_item_dto_from_model(db_order_item)
    return None
    return db_order_item