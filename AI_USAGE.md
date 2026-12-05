# AI Usage

This document describes how AI was used for the additional work on this project, as allowed by Dr. Dorodchi provided the details are documented.

**Student:** Preh Reh (404 Legends, ITSC 3155)
**Tool:** Claude (Anthropic)
**Date:** December 4, 2026

## What the AI did

Claude wrote the code for this additional work, based on my direction and design:

| Work | Files |
|---|---|
| Web front end: categorized menu, entrée customization (meal with side and optional drink, extra toppings, free leave-off options such as "No tomato"), promo codes at checkout, order tracking and a staff board for orders, menu items and promo codes | `api/static/index.html` |
| Serving the front end from FastAPI at `/app` | `api/main.py` |
| New CRUD endpoints for menu items, customers and promotions, plus promo code validation | `api/routers/menu_items.py`, `api/routers/customers.py`, `api/routers/promotions.py`, `api/controllers/menu_items.py`, `api/controllers/customers.py`, `api/controllers/promotions.py` |
| Automatic order totals, including promo discounts, recalculated whenever order items change | `api/controllers/orders.py`, `api/controllers/order_details.py` |
| Starter menu, toppings, leave-off options and promo code seed script | `api/seed.py` |
| Registering the order, order detail, menu item, customer and promotion routes | `api/routers/index.py` |
| Fixing the order and order detail create functions, which used outdated fields (`customer_name`, `sandwich_id`, `amount`) | `api/controllers/orders.py`, `api/controllers/order_details.py` |
| Updating the order controller test to the current fields | `api/tests/test_orders.py` |

## What I did

- Came up with the main idea: turn a basic order-taking API into a fully customizable menu with item descriptions, extra toppings, meal options and leave-off options
- Designed how customization works: entrée only or a meal, a meal includes a side and a drink the customer can decline, extra toppings are priced, leave-off options are free
- Directed the fixes to order placement and promo codes so orders save correctly and discounts apply to the total
- Made design decisions for a realistic demo, such as storing phone and email without sending messages
- Directed the work and the changes along the way
- Reviewed the code
- Ran and tested the application on my own machine
- Committed and pushed the work to this repository

## How the work was checked

- Every API endpoint was called and its responses were checked, including error cases (404 for a missing ID, 422 for a missing field).
- The front end was tested in a browser through full orders: adding a menu item, ordering an entrée as a meal with toppings and leave-off options, applying valid and expired promo codes, tracking an order by tracking number, changing its status as staff and cancelling an order.
- Order totals were checked against hand calculations after adding, changing and removing items and after removing a promo code.
