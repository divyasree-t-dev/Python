
import pyodbc
from contextlib import contextmanager

CONNECTION_STRING = (
    "DRIVER={ODBC Driver 18 for SQL Server};"
    "SERVER=tcp:localhost,1433;"
    "DATABASE=OrderServiceDB;"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;"
    "Connection Timeout=30;"
)


def get_connection():
    return pyodbc.connect(CONNECTION_STRING)


@contextmanager
def get_db_connection():
    conn = None

    try:
        conn = get_connection()
        yield conn
        conn.commit()

    except Exception:
        if conn is not None:
            conn.rollback()
        raise

    finally:
        if conn is not None:
            conn.close()
