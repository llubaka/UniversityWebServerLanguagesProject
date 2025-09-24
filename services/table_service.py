from models.db_models import Table
from models.dtos import TableRead, TableCreate
from sqlalchemy.orm import Session

# CRUD функции за Table

def get_table(db: Session, table_id: int):
    return db.query(Table).filter(Table.id == table_id).first()

def get_tables(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Table).offset(skip).limit(limit).all()

def create_table(db: Session, table: TableCreate):
    db_table = Table(number=table.number)
    db.add(db_table)
    db.commit()
    db.refresh(db_table)
    return db_table

def update_table(db: Session, table_id: int, table: TableCreate):
    db_table = get_table(db, table_id)
    if db_table:
        db_table.number = table.number
        db.commit()
        db.refresh(db_table)
    return db_table

def delete_table(db: Session, table_id: int):
    db_table = get_table(db, table_id)
    if db_table:
        db.delete(db_table)
        db.commit()
    return db_table