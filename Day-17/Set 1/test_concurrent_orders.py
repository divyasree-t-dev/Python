
from concurrent.futures import ThreadPoolExecutor, as_completed
from order_dao import OrderDAO

dao = OrderDAO()

def place_order(order_number):
    try:
        order_id = dao.create(
            f"Customer_{order_number}",
            102,
            1
        )

        return f"Order {order_number} created successfully. ID: {order_id}"

    except Exception as error:
        return f"Order {order_number} failed: {error}"

def test_concurrent_orders():
    print("========== TASK 5: CONCURRENT ORDERS ==========")

    with ThreadPoolExecutor(max_workers=20) as executor:
        futures = [
            executor.submit(place_order, i)
            for i in range(1, 21)
        ]

        for future in as_completed(futures):
            print(future.result())

    print("\n========== FINAL ORDER COUNT ==========")

    orders = dao.list()
    print("Total orders in database:", len(orders))

if __name__ == "__main__":
    test_concurrent_orders()