from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.db.session import get_db
from app.schemas.product import ProductCreate, ProductRead
from app.db.repositories.product_repository import (
    create_product,
    get_products,
    get_product,
    delete_product,
)
from app.core.dependencies import admin_required, staff_required

router = APIRouter(prefix="/products", tags=["Products"])


@router.post("/", response_model=ProductRead, dependencies=[Depends(admin_required)])
def add_product(product: ProductCreate, db: Session = Depends(get_db)):
    return create_product(db, product.name, product.category, product.price)


@router.get("/", response_model=List[ProductRead], dependencies=[Depends(staff_required)])
def list_products(db: Session = Depends(get_db)):
    return get_products(db)


@router.get("/{product_id}", response_model=ProductRead, dependencies=[Depends(staff_required)])
def get_single_product(product_id: int, db: Session = Depends(get_db)):
    product = get_product(db, product_id)
    if not product:
        raise HTTPException(404, "Product not found")
    return product


@router.delete("/{product_id}", dependencies=[Depends(admin_required)])
def remove_product(product_id: int, db: Session = Depends(get_db)):
    deleted = delete_product(db, product_id)
    if not deleted:
        raise HTTPException(404, "Product not found")
    return {"detail": "Deleted successfully"}
