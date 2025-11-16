from typing import Any
from sqlalchemy import Column, Integer
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm import as_declarative

@as_declarative()
class Base:
    id: Any
    __name__: str
    
    # Auto-generate table name
    @declared_attr
    def __tablename__(cls) -> str:
        return cls.__name__.lower()
    
    # Primary key dengan AUTO_INCREMENT untuk MySQL
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)