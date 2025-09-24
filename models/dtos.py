from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from models.enums import UserRole

class UserBase(BaseModel):
    username: str
    email: str

class UserCreate(UserBase):
    password: str
    role: UserRole = UserRole.BASIC

class UserRead(UserBase):
    id: int
    is_active: Optional[bool] = True
    role: UserRole

class ProductBase(BaseModel):
    name: str
    price: float

class ProductCreate(ProductBase):
    pass

class ProductRead(ProductBase):
    id: int

class TableBase(BaseModel):
    number: int

class TableCreate(TableBase):
    pass

class TableRead(TableBase):
    id: int

class OrderBase(BaseModel):
    user_id: int
    table_id: int
    created_at: Optional[datetime] = None

class OrderCreate(OrderBase):
    pass

class OrderRead(OrderBase):
    id: int

class OrderItemBase(BaseModel):
    order_id: int
    product_id: int
    quantity: int

class OrderItemCreate(OrderItemBase):
    pass

class OrderItemRead(OrderItemBase):
    id: int

class BillBase(BaseModel):
    order_id: int
    total: float

class BillCreate(BillBase):
    pass

class BillRead(BillBase):
    id: int

class BillShareBase(BaseModel):
    bill_id: int
    user_id: int
    amount: float

class BillShareCreate(BillShareBase):
    pass

class BillShareRead(BillShareBase):
    id: int
