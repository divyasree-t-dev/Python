
from db_connection import get_db_connection


class OrderDAO:

    # CREATE
    def create(self, customer, product_id, quantity):

        with get_db_connection() as conn:

            cursor = conn.cursor()

            cursor.execute("""
                INSERT INTO Orders
                (CustomerName, ProductID, Quantity, Status)
                OUTPUT INSERTED.OrderID
                VALUES (?, ?, ?, 'Placed')
            """, (customer, product_id, quantity))

            order_id = cursor.fetchone()[0]

            print(f"Order created successfully. ID: {order_id}")

            return order_id

    # READ BY ID
    def get_by_id(self, order_id):

        with get_db_connection() as conn:

            cursor = conn.cursor()

            cursor.execute("""
                SELECT *
                FROM Orders
                WHERE OrderID = ?
            """, (order_id,))

            return cursor.fetchone()

    # UPDATE STATUS
    def update_status(self, order_id, status):

        with get_db_connection() as conn:

            cursor = conn.cursor()

            cursor.execute("""
                UPDATE Orders
                SET Status = ?
                WHERE OrderID = ?
            """, (status, order_id))

            return cursor.rowcount

    # DELETE
    def delete(self, order_id):

        with get_db_connection() as conn:

            cursor = conn.cursor()

            cursor.execute("""
                DELETE FROM Orders
                WHERE OrderID = ?
            """, (order_id,))

            return cursor.rowcount

    # LIST ALL ORDERS
    def list(self):

        with get_db_connection() as conn:

            cursor = conn.cursor()

            cursor.execute("""
                SELECT *
                FROM Orders
                ORDER BY OrderID
            """)

            return cursor.fetchall()
