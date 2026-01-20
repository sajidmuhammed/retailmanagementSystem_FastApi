from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.db.session import get_db
from app.db.models.sale import Sale
from app.core.dependencies import manager_required

router = APIRouter(prefix="/analytics", tags=["Analytics"])


@router.get("/revenue-daily", dependencies=[Depends(manager_required)])
def revenue_daily(db: Session = Depends(get_db)):
    rows = (
        db.query(func.date(Sale.created_at), func.sum(Sale.total_amount))
        .group_by(func.date(Sale.created_at))
        .all()
    )
    return [{"date": str(r[0]), "revenue": float(r[1])} for r in rows]


@router.get("/top-products", dependencies=[Depends(manager_required)])
def top_products(db: Session = Depends(get_db)):
    rows = (
        db.query(Sale.product_id, func.sum(Sale.quantity))
        .group_by(Sale.product_id)
        .order_by(func.sum(Sale.quantity).desc())
        .limit(5)
        .all()
    )
    return [{"product_id": r[0], "quantity_sold": int(r[1])} for r in rows]
