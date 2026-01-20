from app.db.models.inventory import Inventory


def is_low_stock(inv: Inventory) -> bool:
    return inv.stock <= inv.low_stock_threshold
