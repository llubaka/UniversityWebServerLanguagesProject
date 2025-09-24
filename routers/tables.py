from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import engine
from models.dtos import TableRead, TableCreate
from services.table_service import get_table, get_tables, create_table, update_table, delete_table
from sqlalchemy.orm import sessionmaker

router = APIRouter(prefix="/tables", tags=["tables"])
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/", response_model=list[TableRead])
def read_tables(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return get_tables(db, skip=skip, limit=limit)

@router.get("/{table_id}", response_model=TableRead)
def read_table(table_id: int, db: Session = Depends(get_db)):
    db_table = get_table(db, table_id)
    if db_table is None:
        raise HTTPException(status_code=404, detail="Table not found")
    return db_table

@router.post("/", response_model=TableRead)
def create_new_table(table: TableCreate, db: Session = Depends(get_db)):
    db_table = create_table(db, table)
    return db_table

@router.put("/{table_id}", response_model=TableRead)
def update_existing_table(table_id: int, table: TableCreate, db: Session = Depends(get_db)):
    db_table = update_table(db, table_id, table)
    if db_table is None:
        raise HTTPException(status_code=404, detail="Table not found")
    return db_table

@router.delete("/{table_id}", response_model=TableRead)
def delete_existing_table(table_id: int, db: Session = Depends(get_db)):
    db_table = delete_table(db, table_id)
    if db_table is None:
        raise HTTPException(status_code=404, detail="Table not found")
    return db_table
