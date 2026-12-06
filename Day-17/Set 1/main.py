
from order_dao import OrderDAO


dao = OrderDAO()


def test_crud():

    print("\n========== TASK 1: ORDER DAO CRUD ==========")

    # CREATE
    order_id = dao.create(
        "Divya",
        101,
        2
    )

    # READ
    order = dao.get_by_id(order_id)

    print("\nGET BY ID:")
    print(order)

    # UPDATE
    updated = dao.update_status(
        order_id,
        "Shipped"
    )

    print("\nUPDATE STATUS:")
    print("Rows updated:", updated)

    print("Updated Order:", dao.get_by_id(order_id))

    # LIST
    print("\nLIST ALL ORDERS:")

    for order in dao.list():
        print(order)

    # DELETE
    deleted = dao.delete(order_id)

    print("\nDELETE:")
    print("Rows deleted:", deleted)


if __name__ == "__main__":
    test_crud()
