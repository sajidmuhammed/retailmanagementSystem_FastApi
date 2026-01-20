from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.schemas.sale import SaleCreate, SaleRead
from app.db.repositories.sale_repository import create_sale
from app.core.dependencies import staff_required

router = APIRouter(prefix="/sales", tags=["Sales"])

@router.post("/", response_model=SaleRead, dependencies=[Depends(staff_required)])
def add_sale(sale: SaleCreate, db: Session = Depends(get_db)):
    result = create_sale(db, sale.product_id, sale.quantity, sale.customer_id)
    
    if result == "INSUFFICIENT_STOCK":
        raise HTTPException(status_code=400, detail="Not enough stock")

    if not result:
        raise HTTPException(status_code=404, detail="Product not found")

    return result
