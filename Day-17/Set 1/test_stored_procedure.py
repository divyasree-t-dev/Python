from db_connection import get_db_connection

def place_order(customer, product_id, quantity):
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            "{CALL dbo.usp_PlaceOrder (?, ?, ?)}",
            (customer, product_id, quantity)
        )

def get_stock(product_id):
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT Stock FROM Products WHERE ProductID = ?",
            (product_id,)
        )
        return cursor.fetchone()[0]

def test_stored_procedure():
    product_id = 101

    print("\n========== TASK 2: STORED PROCEDURE ==========")

    # Scenario 1: Sufficient stock
    print("\n--- TEST 1: SUFFICIENT STOCK ---")

    before_stock = get_stock(product_id)
    print("Stock before order:", before_stock)

    try:
        place_order("Divya", product_id, 2)
        print("Order placed successfully!")

    except Exception as error:
        print("Order failed:", error)

    after_stock = get_stock(product_id)
    print("Stock after order:", after_stock)

    # Scenario 2: Insufficient stock
    print("\n--- TEST 2: INSUFFICIENT STOCK ---")

    before_stock = get_stock(product_id)
    print("Stock before order:", before_stock)

    try:
        place_order("Divya", product_id, 100000)
        print("Order placed successfully!")

    except Exception as error:
        print("Expected failure:", error)

    after_stock = get_stock(product_id)
    print("Stock after failed order:", after_stock)

    if before_stock == after_stock:
        print("ROLLBACK SUCCESSFUL: Stock unchanged!")
    else:
        print("ROLLBACK FAILED: Stock changed!")

if __name__ == "__main__":
    test_stored_procedure()