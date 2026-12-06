import pyodbc

connection = pyodbc.connect(
    "DRIVER={ODBC Driver 18 for SQL Server};"
    "SERVER=Sree\\SQLEXPRESS;"
    "DATABASE=OrderServiceDB;"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;"
    "Connection Timeout=5;"
)

cursor = connection.cursor()

cursor.execute("SELECT DB_NAME()")

print("Connected Database:", cursor.fetchone()[0])

connection.close()

print("Database connection successful!")