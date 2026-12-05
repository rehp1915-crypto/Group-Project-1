from sqlalchemy.orm import Session
from fastapi import HTTPException, status, Response, Depends
from decimal import Decimal, ROUND_HALF_UP
from ..models import orders as model
from . import promotions as promo_controller

DELIVERY_FEE = Decimal("2.99")  # flat fee for delivery orders
from sqlalchemy.exc import SQLAlchemyError


def recalculate_total(db: Session, order_id):
    """Set total_price = food minus the promotion discount, plus the delivery fee for delivery orders."""
    order = db.query(model.Order).filter(model.Order.id == order_id).first()
    if not order:
        return
    subtotal = sum((Decimal(d.unit_price) * d.quantity for d in order.order_details), Decimal("0"))
    if order.promotion:
        subtotal -= subtotal * Decimal(order.promotion.discount_percent) / 100
    if order.order_type == "delivery":  # the promo discounts the food, not the delivery fee
        subtotal += DELIVERY_FEE
    order.total_price = subtotal.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    db.commit()


def check_promotion(db: Session, promotion_id):
    if promotion_id is not None:
        promo = db.query(promo_controller.model.Promotion).filter(promo_controller.model.Promotion.id == promotion_id).first()
        if not promo:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Promotion not found")
        promo_controller.validate_code(db, promo.code)


def create(db: Session, request):
    check_promotion(db, request.promotion_id)
    new_item = model.Order(
        customer_id=request.customer_id,
        promotion_id=request.promotion_id,
        order_type=request.order_type,
        description=request.description
    )

    try:
        db.add(new_item)
        db.commit()
        recalculate_total(db, new_item.id)  # adds the delivery fee for delivery orders
        db.refresh(new_item)
    except SQLAlchemyError as e:
        error = str(e.__dict__['orig'])
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=error)

    return new_item


def read_all(db: Session):
    try:
        result = db.query(model.Order).all()
    except SQLAlchemyError as e:
        error = str(e.__dict__['orig'])
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=error)
    return result


def read_one(db: Session, item_id):
    try:
        item = db.query(model.Order).filter(model.Order.id == item_id).first()
        if not item:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Id not found!")
    except SQLAlchemyError as e:
        error = str(e.__dict__['orig'])
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=error)
    return item


def update(db: Session, item_id, request):
    try:
        item = db.query(model.Order).filter(model.Order.id == item_id)
        if not item.first():
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Id not found!")
        update_data = request.dict(exclude_unset=True)
        if "promotion_id" in update_data:
            check_promotion(db, update_data["promotion_id"])
        item.update(update_data, synchronize_session=False)
        db.commit()
        if "promotion_id" in update_data or "order_type" in update_data:
            recalculate_total(db, item_id)
    except SQLAlchemyError as e:
        error = str(e.__dict__['orig'])
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=error)
    return item.first()


def delete(db: Session, item_id):
    try:
        item = db.query(model.Order).filter(model.Order.id == item_id)
        if not item.first():
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Id not found!")
        item.delete(synchronize_session=False)
        db.commit()
    except SQLAlchemyError as e:
        error = str(e.__dict__['orig'])
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=error)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
