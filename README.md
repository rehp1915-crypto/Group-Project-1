### Installing necessary packages:  
* `pip install fastapi`
* `pip install "uvicorn[standard]"`  
* `pip install sqlalchemy`  
* `pip install pymysql`
* `pip install pytest`
* `pip install pytest-mock`
* `pip install httpx`
* `pip install cryptography`
### Run the server:
`uvicorn api.main:app --reload`
### Test API by built-in docs:
[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
### Front end (additional work by Preh Reh)
Load the starter menu and promo codes once with `python -m api.seed`, then start the server and open [http://127.0.0.1:8000](http://127.0.0.1:8000).
* **Order:** browse the menu by category, customize entrées (make it a meal with a side and optional drink, add extra toppings), apply a promo code and get a tracking number
* **Delivery:** enter an address; delivery is a flat $2.99
* **Time estimate:** about 10 min + 1 min per item + 2 min per order ahead, shown before ordering, on the confirmation and live while tracking
* **Order limit:** up to 10 items per order
* **Track order:** look up status, items and an updating time estimate by tracking number
* **Staff:** update order status, cancel orders, add menu items and create promo codes

Also added by Preh Reh: menu item, customer and promotion endpoints (`/menuitems`, `/customers`, `/promotions`, including `/promotions/validate/{code}`), automatic order totals with promo discounts and a flat delivery fee, time estimates (`/estimate`, `/estimate/order/{order_id}`), a 10-item order limit, and fixes to the order and order detail controllers.
