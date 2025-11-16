from pydantic import BaseModel
from typing import Generic, TypeVar, List, Optional

DataT = TypeVar('DataT')

class ResponseSchema(BaseModel, Generic[DataT]):
    success: bool = True
    message: str = "Success"
    data: Optional[DataT] = None

class PaginationSchema(BaseModel):
    page: int = 1
    per_page: int = 10
    total: int = 0
    total_pages: int = 0

class PaginatedResponse(BaseModel, Generic[DataT]):
    success: bool = True
    data: List[DataT]
    pagination: PaginationSchema