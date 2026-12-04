# AI Usage

This document describes how AI was used for the additional work on this project, as allowed by Dr. Dorodchi provided the details are documented.

**Student:** Preh Reh (404 Legends, ITSC 3155)
**Tool:** Claude (Anthropic)
**Date:** December 4, 2026

## What the AI did

Claude wrote most of the code for this additional work, based on my instructions:

| Work | Files |
|---|---|
| Web front end: customer ordering, order tracking and a staff order board | `api/static/index.html` |
| Serving the front end from FastAPI at `/app` | `api/main.py` |
| New CRUD endpoints for menu items and customers | `api/routers/menu_items.py`, `api/routers/customers.py`, `api/controllers/menu_items.py`, `api/controllers/customers.py` |
| Registering the order, order detail, menu item and customer routes | `api/routers/index.py` |
| Fixing the order and order detail create functions, which used outdated fields (`customer_name`, `sandwich_id`, `amount`) | `api/controllers/orders.py`, `api/controllers/order_details.py` |
| Updating the order controller test to the current fields | `api/tests/test_orders.py` |

## What I did

- Decided to build a front end and chose the features it needed
- Directed the work and the changes along the way
- Reviewed the code
- Ran and tested the application on my own machine
- Committed and pushed the work to this repository

## How the work was checked

- Every API endpoint was called and its responses were checked, including error cases (404 for a missing ID, 422 for a missing field).
- The front end was tested in a browser through a full order: adding a menu item, placing an order, tracking it by tracking number, changing its status as staff and cancelling an order.
