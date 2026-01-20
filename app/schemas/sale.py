from pydantic import BaseModel


class SaleCreate(BaseModel):
    product_id: int
    quantity: int
    customer_id: int


class SaleRead(BaseModel):
    id: int
    product_id: int
    quantity: int
    total_amount: float
    customer_id: int

    class Config:
        from_attributes = True
