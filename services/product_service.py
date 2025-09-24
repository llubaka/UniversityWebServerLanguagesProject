from models.db_models import Product
from models.dtos import ProductRead, ProductCreate
from sqlalchemy.orm import Session
from models.mapper import product_dto_from_model, product_model_from_create

def get_product(db: Session, product_id: int) -> ProductRead:
    db_product = db.query(Product).filter(Product.id == product_id).first()
    return product_dto_from_model(db_product) if db_product else None

def get_products(db: Session, skip: int = 0, limit: int = 100) -> list[ProductRead]:
    db_products = db.query(Product).offset(skip).limit(limit).all()
    return [product_dto_from_model(product) for product in db_products]

def create_product(db: Session, product: ProductCreate) -> ProductRead:
    db_product = product_model_from_create(product)
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return product_dto_from_model(db_product)

def update_product(db: Session, product_id: int, product: ProductCreate) -> ProductRead:
    db_product = db.query(Product).filter(Product.id == product_id).first()
    if db_product:
        db_product.name = product.name
        db_product.price = product.price
        db.commit()
        db.refresh(db_product)
        return product_dto_from_model(db_product)
    return None

def delete_product(db: Session, product_id: int) -> ProductRead:
    db_product = db.query(Product).filter(Product.id == product_id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return product_dto_from_model(db_product)
    return None
