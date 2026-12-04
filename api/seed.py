"""Load the starter menu and promo codes.

Run once from the project root (with the server stopped or running):
    python -m api.seed
Items or codes that already exist are skipped, so it is safe to run again. Descriptions of existing starter items are refreshed.
"""
from datetime import datetime
from .dependencies.database import SessionLocal
from .models import model_loader
from .models.menu_items import MenuItem
from .models.promotions import Promotion

# (name, category, price, calories, description)
MENU = [
    ("Classic Burger", "entree", "8.99", 650, "Beef patty, lettuce, tomato, pickles and house sauce"),
    ("Cheeseburger", "entree", "9.49", 740, "Beef patty, American cheese, lettuce, tomato, pickles and house sauce"),
    ("Crispy Chicken Sandwich", "entree", "8.49", 620, "Fried chicken breast, slaw and pickles on brioche"),
    ("Grilled Chicken Wrap", "entree", "7.99", 480, "Grilled chicken, greens, tomato and ranch"),
    ("Veggie Burger", "entree", "8.49", 520, "Black bean patty, lettuce, tomato and chipotle mayo"),
    ("Chicken Tenders (4 pc)", "entree", "7.49", 560, "Hand-breaded tenders with a dipping sauce"),
    ("Fries", "side", "2.99", 320, "Crispy seasoned fries"),
    ("Onion Rings", "side", "3.49", 410, "Beer-battered onion rings"),
    ("Side Salad", "side", "3.29", 120, "Mixed greens, tomato and cucumber"),
    ("Mac & Cheese", "side", "3.49", 380, "Creamy three-cheese mac"),
    ("Fountain Soda", "drink", "1.99", 200, "Coke, Diet Coke, Sprite or root beer"),
    ("Lemonade", "drink", "2.49", 180, "Fresh squeezed"),
    ("Iced Tea", "drink", "1.99", 90, "Sweet or unsweet"),
    ("Bottled Water", "drink", "1.49", 0, None),
    ("Chocolate Brownie", "dessert", "2.99", 410, "Warm fudge brownie"),
    ("Milkshake", "dessert", "4.49", 690, "Vanilla, chocolate or strawberry"),
    ("Extra Cheese", "topping", "0.75", 90, None),
    ("Bacon", "topping", "1.50", 120, None),
    ("Avocado", "topping", "1.25", 80, None),
    ("Jalapeños", "topping", "0.50", 5, None),
    ("Grilled Onions", "topping", "0.50", 30, None),
    ("Extra Patty or Chicken", "topping", "2.50", 250, None),
    ("Make it a meal", "meal", "3.49", None, "Adds a side and a drink"),
    # Free "hold the ..." options; each shows only on entrees whose description mentions it
    ("No lettuce", "remove", "0.00", None, None),
    ("No tomato", "remove", "0.00", None, None),
    ("No pickles", "remove", "0.00", None, None),
    ("No cheese", "remove", "0.00", None, None),
    ("No sauce", "remove", "0.00", None, None),
    ("No mayo", "remove", "0.00", None, None),
    ("No slaw", "remove", "0.00", None, None),
    ("No ranch", "remove", "0.00", None, None),
    ("No greens", "remove", "0.00", None, None),
]

# (code, discount percent, expiration)
PROMOS = [
    ("WELCOME10", "10", datetime(2027, 12, 31, 23, 59)),
    ("LEGENDS20", "20", datetime(2027, 6, 30, 23, 59)),
    ("FALL2026", "15", datetime(2026, 11, 30, 23, 59)),  # already expired, for testing
]


def run():
    model_loader.index()
    db = SessionLocal()
    try:
        existing = {m.name: m for m in db.query(MenuItem).all()}
        added = [MenuItem(name=n, category=c, price=p, calories=cal, description=d)
                 for n, c, p, cal, d in MENU if n not in existing]
        for n, c, p, cal, d in MENU:  # keep descriptions current; they drive the "leave off" options
            if n in existing and d:
                existing[n].description = d
        codes = {p.code for p in db.query(Promotion).all()}
        promos = [Promotion(code=c, discount_percent=pct, expiration_date=exp)
                  for c, pct, exp in PROMOS if c not in codes]
        db.add_all(added + promos)
        db.commit()
        print(f"Added {len(added)} menu items and {len(promos)} promo codes.")
    finally:
        db.close()


if __name__ == "__main__":
    run()
