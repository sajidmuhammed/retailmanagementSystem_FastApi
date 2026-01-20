from sqlalchemy.orm import Session
from app.db.models.inventory import Inventory


def get_inventory_by_product(db: Session, product_id: int):
    return db.query(Inventory).filter(Inventory.product_id == product_id).first()


def create_or_update_inventory(db: Session, product_id: int, quantity: int):
    inv = get_inventory_by_product(db, product_id)

    if not inv:
        inv = Inventory(product_id=product_id, stock=quantity)
        db.add(inv)
    else:
        inv.stock += quantity

    db.commit()
    db.refresh(inv)
    return inv


def reduce_stock(db: Session, product_id: int, quantity: int):
    inv = get_inventory_by_product(db, product_id)

    if not inv or inv.stock < quantity:
        return None

    inv.stock -= quantity
    db.commit()
    db.refresh(inv)
    return inv
