
-- DAY 16 SET 3: SALES ANALYTICS
-- Import sales.csv into SQL Server table named Sales.
-- One row represents one order item.

-- 1. REVENUE PER CATEGORY

SELECT category, SUM(quantity * price) AS total_revenue
FROM Sales
WHERE price IS NOT NULL
GROUP BY category
ORDER BY category;


-- 2. TOP 5 CUSTOMERS

SELECT TOP 5 customer_name,
       SUM(quantity * price) AS total_revenue
FROM Sales
WHERE price IS NOT NULL
GROUP BY customer_name
ORDER BY total_revenue DESC;


-- 3. HIGH AND LOW VALUE ORDERS

WITH OrderTotals AS (
    SELECT order_id,
           SUM(quantity * price) AS order_total
    FROM Sales
    WHERE price IS NOT NULL
    GROUP BY order_id
)
SELECT order_id, order_total,
       CASE
           WHEN order_total >= 5000 THEN 'High Value'
           ELSE 'Low Value'
       END AS order_type
FROM OrderTotals
ORDER BY order_id;


-- 4. MONTH-WISE SALES

SELECT CONVERT(CHAR(7), order_date, 120) AS sales_month,
       SUM(quantity * price) AS monthly_sales
FROM Sales
WHERE price IS NOT NULL
GROUP BY CONVERT(CHAR(7), order_date, 120)
ORDER BY sales_month;


-- 5. REPEAT CUSTOMERS

SELECT customer_name,
       COUNT(DISTINCT order_id) AS order_count
FROM Sales
WHERE price IS NOT NULL
GROUP BY customer_name
HAVING COUNT(DISTINCT order_id) > 1
ORDER BY customer_name;


-- 6. AVERAGE BASKET VALUE

WITH OrderTotals AS (
    SELECT order_id,
           SUM(quantity * price) AS basket_value
    FROM Sales
    WHERE price IS NOT NULL
    GROUP BY order_id
)
SELECT AVG(basket_value) AS average_basket_value
FROM OrderTotals;


-- 7. REGION -> CITY -> ORDER COUNT

SELECT region, city,
       COUNT(DISTINCT order_id) AS order_count
FROM Sales
WHERE price IS NOT NULL
GROUP BY region, city
ORDER BY region, city;


-- 8. MEAN BASKET VALUE

WITH OrderTotals AS (
    SELECT order_id,
           SUM(quantity * price) AS basket_value
    FROM Sales
    WHERE price IS NOT NULL
    GROUP BY order_id
)
SELECT AVG(basket_value) AS mean_basket_value
FROM OrderTotals;
