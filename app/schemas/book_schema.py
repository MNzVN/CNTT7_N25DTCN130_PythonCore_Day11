from pydantic import BaseModel
from pydantic import Field


class BookCreate(BaseModel):
    title: str = Field(..., min_length=1)
    author: str = Field(..., min_length=1)
    category: str = Field(...,min_length=1)
    price: float = Field(..., gt=0)
    borrow_count: int = Field(default=0, ge=0)
    available_quantity: int = Field(default=0, ge=0)


class BookResponse(BookCreate):
    id: int

    class Config:
        from_attributes = True