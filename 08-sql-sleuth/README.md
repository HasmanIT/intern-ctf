# 08 · SQL Sleuth

Marketing wants to thank our **top 3 customers for March 2025** with a gift card. They need names and amounts by lunch.

`shop.sql` builds a small SQLite database with four tables: `customers`, `products`, `orders` and `order_items`. Prices are stored in **paise** (100 paise = 1 rupee).

## Your task

Write a query in `query.sql` that returns the **3 customers who spent the most on paid orders placed in March 2025**, highest first, with two columns:

| column | meaning |
| --- | --- |
| name | the customer's name |
| total | what they spent on those orders, **in rupees** (e.g. `1234.50`) |

Only orders whose `status` is `'paid'` count. What a customer spent is what they were **actually charged** for each item, times the quantity.

```bash
python run_query.py --schema     # see the tables
python run_query.py "SELECT * FROM orders LIMIT 5"
python run_query.py              # runs query.sql
python check.py                  # prints your flag once query.sql is right
```

Paste the `FLAG{...}` it prints into the test platform. Python's built-in `sqlite3` is all you need; nothing to install.

**Watch out:** `placed_at` is text like `2025-03-31 23:30:00`. Think about the very last evening of March.
