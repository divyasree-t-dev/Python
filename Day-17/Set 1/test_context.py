from db_connection import get_db_connection

print("Testing context manager...")

with get_db_connection() as conn:
    cursor = conn.cursor()
    cursor.execute("SELECT DB_NAME()")
    print("Connected:", cursor.fetchone()[0])

print("Context manager working successfully!")