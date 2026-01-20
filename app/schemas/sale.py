from pydantic import BaseModel


class SaleCreate(BaseModel):
    product_id: int
    quantity: int


class SaleRead(BaseModel):
    id: int
    product_id: int
    quantity: int
    total_amount: float

    class Config:
        from_attributes = True
