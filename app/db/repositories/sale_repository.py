from sqlalchemy.orm import Session
from app.db.models.sale import Sale
from app.db.models.product import Product
from app.db.repositories.inventory_repository import reduce_stock


def create_sale(
    db: Session,
    product_id: int,
    quantity: int,
    customer_id: int
    ):
    product = db.query(Product).filter(Product.id == product_id).first()

    if not product:
        return None

    inv = reduce_stock(db, product_id, quantity)
    if not inv:
        return "INSUFFICIENT_STOCK"

    total = product.price * quantity

    sale = Sale(
        product_id=product_id,
        customer_id=customer_id,
        quantity=quantity,
        total_amount=total
    )

    db.add(sale)
    db.commit()
    db.refresh(sale)
    return sale
