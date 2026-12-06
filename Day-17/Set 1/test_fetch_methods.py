
from db_connection import get_db_connection

def test_fetch_methods():
    print("========== TASK 4: FETCH METHODS ==========")

    with get_db_connection() as conn:
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM vw_order_summary")

        # fetchone()
        print("\n--- FETCHONE ---")
        row = cursor.fetchone()
        print(row)

    with get_db_connection() as conn:
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM vw_order_summary")

        # fetchmany()
        print("\n--- FETCHMANY (2 ROWS) ---")
        rows = cursor.fetchmany(2)

        for row in rows:
            print(row)

    with get_db_connection() as conn:
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM vw_order_summary")

        # fetchall()
        print("\n--- FETCHALL ---")
        rows = cursor.fetchall()

        for row in rows:
            print(row)

        print("\nTotal rows fetched:", len(rows))

if __name__ == "__main__":
    test_fetch_methods()