from db_connection import get_db_connection


def unsafe_query(customer_name):
    print("\n--- UNSAFE QUERY ---")

    query = (
        "SELECT * FROM Orders "
        f"WHERE CustomerName = '{customer_name}'"
    )

    print("SQL Query:", query)

    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(query)
        return cursor.fetchall()


def safe_query(customer_name):
    print("\n--- SAFE PARAMETERIZED QUERY ---")

    query = "SELECT * FROM Orders WHERE CustomerName = ?"

    print("SQL Query:", query)
    print("Parameter:", customer_name)

    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(query, (customer_name,))
        return cursor.fetchall()


def test_sql_injection():
    # Harmless SQL injection demonstration
    malicious_input = "' OR '1'='1' --"

    print("========== TASK 3: SQL INJECTION ==========")
    print("Input:", malicious_input)

    unsafe_result = unsafe_query(malicious_input)

    print("\nUnsafe query result:")
    for row in unsafe_result:
        print(row)

    safe_result = safe_query(malicious_input)

    print("\nSafe query result:")
    for row in safe_result:
        print(row)

    print("\n========== COMPARISON ==========")
    print("Unsafe rows returned:", len(unsafe_result))
    print("Safe rows returned:", len(safe_result))


if __name__ == "__main__":
    test_sql_injection()
