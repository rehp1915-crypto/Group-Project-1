from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from ..controllers import estimates as controller
from ..dependencies.database import get_db

router = APIRouter(tags=['Estimates'], prefix="/estimate")


@router.get("/")
def cart_estimate(items: int = Query(ge=0, le=100), db: Session = Depends(get_db)):
    return controller.for_cart(db, items)


@router.get("/order/{order_id}")
def order_estimate(order_id: int, db: Session = Depends(get_db)):
    return controller.for_order(db, order_id)
