-- Write your query here. Run it with:  python run_query.py
-- It must return exactly 3 rows with two columns: the customer's name, and their total in rupees.
SELECT name, 0 AS total
FROM customers
LIMIT 3;
