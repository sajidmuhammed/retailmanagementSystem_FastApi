from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db import get_db
from app.schemas.sale import SaleCreate, SaleRead
from app.db.repositories.sale_repository import create_sale

router = APIRouter(prefix="/sales", tags=["Sales"])
from app.core.dependencies import staff_required

@router.post("/", response_model=SaleRead, dependencies=[Depends(staff_required)])
def add_sale(sale: SaleCreate, db: Session = Depends(get_db)):

    result = create_sale(db, sale.product_id, sale.quantity)

    if result == "INSUFFICIENT_STOCK":
        raise HTTPException(400, "Not enough stock")

    if not result:
        raise HTTPException(404, "Product not found")

    return result
