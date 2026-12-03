
import csv
import random

from collections import Counter, defaultdict
from itertools import groupby
from statistics import mean
from datetime import date, timedelta


# ============================================================
# TASK 3: CUSTOM DATA QUALITY EXCEPTION
# ============================================================

class DataQualityError(Exception):
    """Raised when sales data contains invalid or missing values."""
    pass


# ============================================================
# GENERATE SAMPLE SALES DATA
# ============================================================

def generate_sales_data():

    random.seed(42)

    customers = [
        ("C001", "Asha", "North", "Chennai"),
        ("C002", "Bala", "South", "Coimbatore"),
        ("C003", "Divya", "North", "Chennai"),
        ("C004", "Kavin", "West", "Mumbai"),
        ("C005", "Meena", "East", "Kolkata"),
        ("C006", "Arun", "South", "Madurai"),
        ("C007", "Priya", "West", "Pune"),
        ("C008", "Rahul", "East", "Delhi"),
        ("C009", "Nisha", "North", "Chennai"),
        ("C010", "Vijay", "South", "Bangalore")
    ]

    products = [
        ("Laptop", "Electronics", 45000),
        ("Mobile", "Electronics", 18000),
        ("Chair", "Furniture", 3500),
        ("Table", "Furniture", 7000),
        ("Shirt", "Clothing", 1200),
        ("Shoes", "Clothing", 2500),
        ("Book", "Stationery", 400),
        ("Notebook", "Stationery", 100)
    ]

    fieldnames = [
        "order_id", "customer_id", "customer_name",
        "order_date", "product_name", "category",
        "quantity", "price", "region", "city"
    ]

    with open("sales.csv", "w", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()

        start_date = date(2026, 1, 1)

        for order_number in range(1, 61):

            customer = random.choice(customers)

            order_date = start_date + timedelta(
                days=random.randint(0, 330)
            )

            item_count = random.randint(1, 3)

            for item_number in range(item_count):

                product = random.choice(products)

                row = {
                    "order_id": f"ORD{order_number:03d}",
                    "customer_id": customer[0],
                    "customer_name": customer[1],
                    "order_date": order_date.isoformat(),
                    "product_name": product[0],
                    "category": product[1],
                    "quantity": random.randint(1, 4),
                    "price": product[2],
                    "region": customer[2],
                    "city": customer[3]
                }

                # Add missing price records
                if order_number % 15 == 0 and item_number == 0:
                    row["price"] = ""

                writer.writerow(row)

    print("Sample sales.csv generated successfully.")


# ============================================================
# READ AND VALIDATE SALES DATA
# ============================================================

def load_sales_data():

    valid_records = []
    invalid_records = []

    with open("sales.csv", "r", newline="", encoding="utf-8") as file:

        reader = csv.DictReader(file)

        for row in reader:

            try:

                if not row["price"]:
                    raise DataQualityError(
                        f"Missing price in order {row['order_id']}"
                    )

                price = float(row["price"])
                quantity = int(row["quantity"])

                if price <= 0 or quantity <= 0:
                    raise DataQualityError(
                        f"Invalid price or quantity in {row['order_id']}"
                    )

                row["price"] = price
                row["quantity"] = quantity
                row["order_date"] = date.fromisoformat(row["order_date"])

                row["revenue"] = price * quantity

                valid_records.append(row)

            except (DataQualityError, ValueError) as error:

                invalid_records.append(str(error))

                print(f"DATA QUALITY ERROR: {error}")

    print("\nDATA VALIDATION SUMMARY")
    print("-" * 45)
    print(f"Valid records: {len(valid_records)}")
    print(f"Invalid records: {len(invalid_records)}")
    print("Pipeline continued for valid records.")

    return valid_records, invalid_records


# ============================================================
# HELPER: CALCULATE ORDER TOTALS
# ============================================================

def calculate_order_totals(records):

    order_totals = defaultdict(float)

    for row in records:
        order_totals[row["order_id"]] += row["revenue"]

    return order_totals


# ============================================================
# TASK 1: SIX ANALYTICS FUNCTIONS
# ============================================================

# 1. Revenue per category using Counter

def revenue_per_category(records):

    revenue = Counter()

    for row in records:
        revenue[row["category"]] += row["revenue"]

    return dict(revenue)


# 2. Top-N customers by revenue

def top_n_customers(records, n=5):

    customer_revenue = defaultdict(float)

    for row in records:
        customer_revenue[row["customer_name"]] += row["revenue"]

    return sorted(
        customer_revenue.items(),
        key=lambda item: item[1],
        reverse=True
    )[:n]


# 3. High-value and low-value orders

def partition_orders(records, threshold=5000):

    order_totals = calculate_order_totals(records)

    high_value = {
        order: total
        for order, total in order_totals.items()
        if total >= threshold
    }

    low_value = {
        order: total
        for order, total in order_totals.items()
        if total < threshold
    }

    return high_value, low_value


# 4. Month-wise sales using itertools.groupby

def month_wise_sales(records):

    sorted_records = sorted(
        records,
        key=lambda row: row["order_date"].strftime("%Y-%m")
    )

    monthly_sales = {}

    for month, group in groupby(
        sorted_records,
        key=lambda row: row["order_date"].strftime("%Y-%m")
    ):

        monthly_sales[month] = sum(
            row["revenue"] for row in group
        )

    return monthly_sales


# 5. Repeat customers

def repeat_customers(records):

    customer_orders = defaultdict(set)

    for row in records:
        customer_orders[row["customer_name"]].add(
            row["order_id"]
        )

    return {
        customer: len(orders)
        for customer, orders in customer_orders.items()
        if len(orders) > 1
    }


# 6. Average basket value using generator expression

def average_basket(records):

    order_totals = calculate_order_totals(records)

    basket_values = (
        total for total in order_totals.values()
    )

    return mean(basket_values)


# ============================================================
# TASK 2: STATISTICS.MEAN AND MULTI-LEVEL GROUPING
# ============================================================

def regional_analytics(records):

    order_totals = calculate_order_totals(records)

    basket_average = mean(
        total for total in order_totals.values()
    )

    region_data = defaultdict(lambda: defaultdict(set))

    for row in records:

        region_data[row["region"]][row["city"]].add(
            row["order_id"]
        )

    region_city_counts = {
        region: {
            city: len(orders)
            for city, orders in cities.items()
        }
        for region, cities in region_data.items()
    }

    return basket_average, region_city_counts


# ============================================================
# TASK 4: PYTHON ANALYTICS RESULTS
# ============================================================

def generate_results(records):

    category_revenue = revenue_per_category(records)

    top_customers = top_n_customers(records)

    high_orders, low_orders = partition_orders(records)

    monthly_sales = month_wise_sales(records)

    repeat_customer_data = repeat_customers(records)

    avg_basket = average_basket(records)

    avg_basket_mean, region_city = regional_analytics(records)

    results = {
        "Revenue per category": category_revenue,
        "Top 5 customers": top_customers,
        "High value orders": high_orders,
        "Low value orders": low_orders,
        "Month-wise sales": monthly_sales,
        "Repeat customers": repeat_customer_data,
        "Average basket value": round(avg_basket, 2),
        "Mean basket value": round(avg_basket_mean, 2),
        "Region-city order count": region_city
    }

    return results


# ============================================================
# SAVE PYTHON RESULTS TO CSV
# ============================================================

def save_results(results):

    with open("results.csv", "w", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        writer.writerow(["Analytics", "Python Result"])

        for name, value in results.items():

            writer.writerow([name, str(value)])


# ============================================================
# TASK 4: EQUIVALENT SQL SERVER QUERIES
# ============================================================

def generate_sql_queries():

    sql = r"""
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
"""

    with open("sql_queries.sql", "w", encoding="utf-8") as file:
        file.write(sql)


# ============================================================
# TASK 4: RECONCILIATION REPORT
# ============================================================

def generate_reconciliation_note(results, invalid_records):

    with open(
        "reconciliation_note.txt",
        "w",
        encoding="utf-8"
    ) as file:

        file.write("PYTHON VS SQL RECONCILIATION REPORT\n")
        file.write("=" * 55 + "\n\n")

        file.write("ANALYTICS COMPARISON\n")
        file.write("-" * 55 + "\n")

        for name, value in results.items():

            file.write(f"\nAnalytics: {name}\n")
            file.write(f"Python Result: {value}\n")
            file.write("SQL Result: Refer to sql_queries.sql\n")
            file.write("Status: SQL execution pending\n")

        file.write("\nDATA QUALITY SUMMARY\n")
        file.write("-" * 55 + "\n")

        file.write(
            f"Invalid records skipped: {len(invalid_records)}\n"
        )

        file.write("\nRECONCILIATION NOTES\n")
        file.write("-" * 55 + "\n")

        file.write(
            "Both Python and SQL use the same valid sales records.\n"
        )

        file.write(
            "Rows with missing or invalid prices are excluded "
            "from both calculations.\n"
        )

        file.write(
            "Any differences after SQL execution should be "
            "checked for rounding, NULL handling, grouping, "
            "and sorting.\n"
        )

        file.write(
            "\nFinal comparison must be completed after executing "
            "sql_queries.sql in SQL Server.\n"
        )


# ============================================================
# DISPLAY RESULTS
# ============================================================

def display_results(results):

    print("\n" + "=" * 60)
    print("SALES ANALYTICS REPORT")
    print("=" * 60)

    for name, value in results.items():

        print(f"\n{name.upper()}")
        print("-" * 50)

        if isinstance(value, dict):

            for key, item in value.items():
                print(f"{key}: {item}")

        elif isinstance(value, list):

            for item in value:
                print(item)

        else:
            print(value)


# ============================================================
# TASK 5: WHEN TO USE A PLAIN LOOP
# ============================================================

def loop_explanation():

    print("\nPLAIN LOOP VS COMPREHENSION")
    print("-" * 50)

    print("""
COMPREHENSION:
- Short and concise.
- Suitable for simple filtering and transformation.
- Useful when creating lists and dictionaries.

PLAIN LOOP:
- Better for complex business logic.
- Easier to debug step by step.
- Supports multiple conditions and operations.
- Better when exception handling is required
  for individual records.

CONCLUSION:
Use comprehensions for simple operations.
Use plain loops for complex processing.
""")


# ============================================================
# MAIN FUNCTION
# ============================================================

if __name__ == "__main__":

    print("=" * 60)
    print("SALES ANALYTICS AND SQL RECONCILIATION")
    print("=" * 60)

    generate_sales_data()

    records, invalid_records = load_sales_data()

    results = generate_results(records)

    display_results(results)

    save_results(results)

    generate_sql_queries()

    generate_reconciliation_note(results, invalid_records)

    loop_explanation()

    print("\nGENERATED FILES")
    print("-" * 40)
    print("1. sales.csv")
    print("2. results.csv")
    print("3. sql_queries.sql")
    print("4. reconciliation_note.txt")

    print("\nSales Analytics Completed Successfully!")
