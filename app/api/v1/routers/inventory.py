from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.schemas.inventory import InventoryRead
from app.db.repositories.inventory_repository import (
    create_or_update_inventory,
    reduce_stock,
)
from app.core.dependencies import admin_required, manager_required

router = APIRouter(prefix="/inventory", tags=["Inventory"])


@router.post("/add", response_model=InventoryRead, dependencies=[Depends(admin_required)])
def add_stock(product_id: int, quantity: int, db: Session = Depends(get_db)):
    return create_or_update_inventory(db, product_id, quantity)


@router.post("/reduce", response_model=InventoryRead, dependencies=[Depends(manager_required)])
def remove_stock(product_id: int, quantity: int, db: Session = Depends(get_db)):
    inv = reduce_stock(db, product_id, quantity)
    if not inv:
        raise HTTPException(400, "Not enough stock")
    return inv
