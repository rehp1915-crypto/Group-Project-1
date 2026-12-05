from sqlalchemy.orm import Session
from fastapi import HTTPException, status, Response, Depends
from ..models import order_details as model
from ..models.orders import Order
from ..models.menu_items import MenuItem
from .orders import recalculate_total

MAX_ITEMS = 10  # most items allowed in one order
ADDON_CATEGORIES = ("topping", "meal", "remove")


def counts_as_item(menu_item, unit_price):
    # toppings, meal upgrades, leave-offs and $0 included sides/drinks don't count toward order size
    return menu_item is not None and menu_item.category not in ADDON_CATEGORIES and float(unit_price) > 0


def check_order_size(db: Session, order_id, menu_item_id, unit_price, quantity, exclude_detail_id=None):
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        return
    count = sum(d.quantity for d in order.order_details
                if d.id != exclude_detail_id and counts_as_item(d.menu_item, d.unit_price))
    if counts_as_item(db.query(MenuItem).filter(MenuItem.id == menu_item_id).first(), unit_price):
        count += quantity
    if count > MAX_ITEMS:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                            detail=f"Orders are limited to {MAX_ITEMS} items")
from sqlalchemy.exc import SQLAlchemyError


def create(db: Session, request):
    check_order_size(db, request.order_id, request.menu_item_id, request.unit_price, request.quantity)
    new_item = model.OrderDetail(
        order_id=request.order_id,
        menu_item_id=request.menu_item_id,
        quantity=request.quantity,
        unit_price=request.unit_price
    )

    try:
        db.add(new_item)
        db.commit()
        recalculate_total(db, new_item.order_id)
        db.refresh(new_item)
    except SQLAlchemyError as e:
        error = str(e.__dict__['orig'])
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=error)

    return new_item


def read_all(db: Session):
    try:
        result = db.query(model.OrderDetail).all()
    except SQLAlchemyError as e:
        error = str(e.__dict__['orig'])
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=error)
    return result


def read_one(db: Session, item_id):
    try:
        item = db.query(model.OrderDetail).filter(model.OrderDetail.id == item_id).first()
        if not item:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Id not found!")
    except SQLAlchemyError as e:
        error = str(e.__dict__['orig'])
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=error)
    return item


def update(db: Session, item_id, request):
    try:
        item = db.query(model.OrderDetail).filter(model.OrderDetail.id == item_id)
        if not item.first():
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Id not found!")
        update_data = request.dict(exclude_unset=True)
        current = item.first()
        if "quantity" in update_data:
            check_order_size(db, current.order_id, current.menu_item_id, current.unit_price,
                             update_data["quantity"], exclude_detail_id=current.id)
        item.update(update_data, synchronize_session=False)
        db.commit()
        recalculate_total(db, current.order_id)
    except SQLAlchemyError as e:
        error = str(e.__dict__['orig'])
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=error)
    return item.first()


def delete(db: Session, item_id):
    try:
        item = db.query(model.OrderDetail).filter(model.OrderDetail.id == item_id)
        if not item.first():
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Id not found!")
        order_id = item.first().order_id
        item.delete(synchronize_session=False)
        db.commit()
        recalculate_total(db, order_id)
    except SQLAlchemyError as e:
        error = str(e.__dict__['orig'])
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=error)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
