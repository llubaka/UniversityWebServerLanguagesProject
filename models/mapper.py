from models.db_models import User, Product, Table, Order, OrderItem, Bill, BillShare
from models.dtos import *

# Mapper functions between DTOs and ORM models

def user_model_from_create(dto: UserCreate) -> User:
    return User(username=dto.username, email=dto.email, hashed_password="", is_active=True)

def user_dto_from_model(model: User) -> UserRead:
    return UserRead(id=model.id, username=model.username, email=model.email, is_active=model.is_active)

def product_model_from_create(dto: ProductCreate) -> Product:
    return Product(name=dto.name, price=dto.price)

def product_dto_from_model(model: Product) -> ProductRead:
    return ProductRead(id=model.id, name=model.name, price=model.price)

def table_model_from_create(dto: TableCreate) -> Table:
    return Table(number=dto.number)

def table_dto_from_model(model: Table) -> TableRead:
    return TableRead(id=model.id, number=model.number)

def order_model_from_create(dto: OrderCreate) -> Order:
    return Order(user_id=dto.user_id, table_id=dto.table_id, created_at=dto.created_at)

def order_dto_from_model(model: Order) -> OrderRead:
    return OrderRead(id=model.id, user_id=model.user_id, table_id=model.table_id, created_at=model.created_at)

def order_item_model_from_create(dto: OrderItemCreate) -> OrderItem:
    return OrderItem(order_id=dto.order_id, product_id=dto.product_id, quantity=dto.quantity)

def order_item_dto_from_model(model: OrderItem) -> OrderItemRead:
    return OrderItemRead(id=model.id, order_id=model.order_id, product_id=model.product_id, quantity=model.quantity)

def bill_model_from_create(dto: BillCreate) -> Bill:
    return Bill(order_id=dto.order_id, total=dto.total)

def bill_dto_from_model(model: Bill) -> BillRead:
    return BillRead(id=model.id, order_id=model.order_id, total=model.total)

def bill_share_model_from_create(dto: BillShareCreate) -> BillShare:
    return BillShare(bill_id=dto.bill_id, user_id=dto.user_id, amount=dto.amount)

def bill_share_dto_from_model(model: BillShare) -> BillShareRead:
    return BillShareRead(id=model.id, bill_id=model.bill_id, user_id=model.user_id, amount=model.amount)
