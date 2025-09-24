from fastapi import FastAPI
from routers import auth, users, products, tables, orders, order_items, bills, bill_shares
from database import database

app = FastAPI()

@app.on_event("startup")
async def startup():
    await database.connect()

@app.on_event("shutdown")
async def shutdown():
    await database.disconnect()

@app.get("/")
async def hello():
    return {"message": "Simple FastAPI app in uni."}

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(products.router)
app.include_router(tables.router)
app.include_router(orders.router)
app.include_router(order_items.router)
app.include_router(bills.router)
app.include_router(bill_shares.router)