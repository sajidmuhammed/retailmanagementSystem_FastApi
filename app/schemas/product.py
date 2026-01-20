from pydantic import BaseModel
from typing import Optional


class ProductBase(BaseModel):
    name: str
    category: Optional[str] = None
    price: float


class ProductCreate(ProductBase):
    pass


class ProductRead(ProductBase):
    id: int

    class Config:
        from_attributes = True
