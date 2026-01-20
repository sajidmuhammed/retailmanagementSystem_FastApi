from pydantic import BaseModel


class InventoryBase(BaseModel):
    product_id: int
    stock: int
    low_stock_threshold: int = 5


class InventoryCreate(InventoryBase):
    pass


class InventoryRead(InventoryBase):
    id: int

    class Config:
        from_attributes = True
