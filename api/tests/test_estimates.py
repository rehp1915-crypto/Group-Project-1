from decimal import Decimal
from ..controllers.estimates import estimate
from ..controllers.orders import DELIVERY_FEE


def test_estimate_is_base_plus_items_plus_orders_ahead():
    assert estimate(items=3, orders_ahead=2) == {"min_minutes": 17, "max_minutes": 22, "orders_ahead": 2}


def test_empty_kitchen_estimate():
    assert estimate(items=0, orders_ahead=0)["min_minutes"] == 10


def test_delivery_fee_is_flat():
    assert DELIVERY_FEE == Decimal("2.99")
