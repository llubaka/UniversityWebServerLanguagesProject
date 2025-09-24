from database import database
from models import User, Product
from schemas import UserCreate, ProductCreate
from sqlalchemy import select

async def create_user(user: UserCreate):
    query = User.__table__.insert().values(name=user.name)
    user_id = await database.execute(query)
    return {"id": user_id, "name": user.name}

async def get_users():
    query = select(User.__table__)  
    return await database.fetch_all(query)

async def create_product(product: ProductCreate):
    query = Product.__table__.insert().values(
        name=product.name,
        description=product.description,
        price=product.price
    )
    product_id = await database.execute(query)
    return {
        "id": product_id,
        "name": product.name,
        "description": product.description,
        "price": product.price
    }