from models.db_models import OrderItem
from models.dtos import OrderItemRead, OrderItemCreate
from sqlalchemy.orm import Session

# CRUD функции за OrderItem

def get_order_item(db: Session, order_item_id: int):
    return db.query(OrderItem).filter(OrderItem.id == order_item_id).first()

def get_order_items(db: Session, skip: int = 0, limit: int = 100):
    return db.query(OrderItem).offset(skip).limit(limit).all()

def create_order_item(db: Session, order_item: OrderItemCreate):
    db_order_item = OrderItem(
        order_id=order_item.order_id,
        product_id=order_item.product_id,
        quantity=order_item.quantity
    )
    db.add(db_order_item)
    db.commit()
    db.refresh(db_order_item)
    return db_order_item

def update_order_item(db: Session, order_item_id: int, order_item: OrderItemCreate):
    db_order_item = get_order_item(db, order_item_id)
    if db_order_item:
        db_order_item.order_id = order_item.order_id
        db_order_item.product_id = order_item.product_id
        db_order_item.quantity = order_item.quantity
        db.commit()
        db.refresh(db_order_item)
    return db_order_item

def delete_order_item(db: Session, order_item_id: int):
    db_order_item = get_order_item(db, order_item_id)
    if db_order_item:
        db.delete(db_order_item)
        db.commit()
    return db_order_item