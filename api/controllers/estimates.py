from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from ..models.orders import Order
from .order_details import counts_as_item

BASE_MIN, MIN_PER_ITEM, MIN_PER_ORDER_AHEAD = 10, 1, 2
IN_KITCHEN = ("pending", "preparing")


def estimate(items, orders_ahead):
    """Ready time = 10 min + 1 min per item + 2 min per order ahead, shown as a range."""
    low = BASE_MIN + MIN_PER_ITEM * items + MIN_PER_ORDER_AHEAD * orders_ahead
    return {"min_minutes": low, "max_minutes": low + 5, "orders_ahead": orders_ahead}


def _orders_ahead(db: Session, before_id=None):
    q = db.query(Order).filter(Order.status.in_(IN_KITCHEN))
    if before_id is not None:
        q = q.filter(Order.id < before_id)
    return q.count()


def for_cart(db: Session, items):
    return estimate(items, _orders_ahead(db))


def for_order(db: Session, order_id):
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Id not found!")
    if order.status not in IN_KITCHEN:
        return {"status": order.status, "min_minutes": 0, "max_minutes": 0, "orders_ahead": 0}
    items = sum(d.quantity for d in order.order_details if counts_as_item(d.menu_item, d.unit_price))
    return {"status": order.status, **estimate(items, _orders_ahead(db, before_id=order.id))}
