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
Start the server, then open [http://127.0.0.1:8000](http://127.0.0.1:8000).
* **Order:** browse the menu, build an order and get a tracking number
* **Track order:** look up status and items by tracking number
* **Staff:** update order status, cancel orders and add menu items

Also added by Preh Reh: menu item and customer endpoints (`/menuitems`, `/customers`) and fixes to the order and order detail controllers.
