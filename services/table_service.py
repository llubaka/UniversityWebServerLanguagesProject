from models.db_models import Table
from models.dtos import TableRead, TableCreate
from sqlalchemy.orm import Session
from models.mapper import table_dto_from_model, table_model_from_create

def get_table(db: Session, table_id: int) -> TableRead:
    db_table = db.query(Table).filter(Table.id == table_id).first()
    return table_dto_from_model(db_table) if db_table else None

def get_tables(db: Session, skip: int = 0, limit: int = 100) -> list[TableRead]:
    db_tables = db.query(Table).offset(skip).limit(limit).all()
    return [table_dto_from_model(table) for table in db_tables]

def create_table(db: Session, table: TableCreate) -> TableRead:
    db_table = table_model_from_create(table)
    db.add(db_table)
    db.commit()
    db.refresh(db_table)
    return table_dto_from_model(db_table)

def update_table(db: Session, table_id: int, table: TableCreate) -> TableRead:
    db_table = db.query(Table).filter(Table.id == table_id).first()
    if db_table:
        db_table.number = table.number
        db.commit()
        db.refresh(db_table)
        return table_dto_from_model(db_table)
    return None

def delete_table(db: Session, table_id: int) -> TableRead:
    db_table = db.query(Table).filter(Table.id == table_id).first()
    if db_table:
        db.delete(db_table)
        db.commit()
        return table_dto_from_model(db_table)
    return None
    return db_table