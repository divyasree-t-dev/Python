# Set 1 – Order Service Persistence Layer

## Overview
This project implements an Order Service Persistence Layer using Python and Microsoft SQL Server. It demonstrates database connectivity, CRUD operations, transaction management, SQL injection prevention, data fetching techniques, and concurrent order processing.

## Technologies Used
- Python 3.12
- Microsoft SQL Server Express
- pyodbc
- ODBC Driver 18 for SQL Server
- ThreadPoolExecutor
- SQL

## Project Structure

```text
Set 1/
│
├── database.sql
├── db_connection.py
├── order_dao.py
├── main.py
├── test_connection.py
├── test_context.py
├── test_stored_procedure.py
├── test_sql_injection.py
├── test_fetch_methods.py
├── test_concurrent_orders.py
├── requirements.txt
└── README.md
```

## Tasks Implemented

### Task 1 – OrderDAO CRUD Operations
- Implemented Create, Read, Update, and Delete operations using pyodbc.
- Used parameterized SQL queries.
- Implemented a database connection context manager.
- Added automatic commit, rollback, and connection closing.

### Task 2 – Stored Procedure and Transaction Management
- Implemented the `usp_PlaceOrder` stored procedure.
- Checked product availability before placing orders.
- Reduced product stock after successful order placement.
- Used SQL transactions with COMMIT and ROLLBACK.
- Verified rollback when insufficient stock was available.

### Task 3 – SQL Injection Prevention
- Demonstrated SQL injection using an unsafe SQL query.
- Implemented parameterized queries to prevent SQL injection.
- Compared the results of unsafe and safe queries.

### Task 4 – SQL View and Fetch Methods
- Created and used the `vw_order_summary` SQL view.
- Demonstrated `fetchone()`, `fetchmany()`, and `fetchall()`.
- Compared their memory usage and suitable use cases.

### Task 5 – Concurrent Order Processing
- Used Python's `ThreadPoolExecutor`.
- Processed 20 order requests concurrently.
- Used separate database connections for individual operations.
- Verified that all 20 orders were successfully inserted into the database.

## Database Configuration

Database Name: `OrderServiceDB`

Tables:
- Products
- Orders

Stored Procedure:
- `usp_PlaceOrder`

View:
- `vw_order_summary`

## Installation and Setup

### 1. Install Python Dependency

```bash
python -m pip install -r requirements.txt
```

### 2. Configure Database

Execute the SQL script using SQL Server:

```bash
sqlcmd -S ".\SQLEXPRESS" -E -C -i "database.sql"
```

### 3. Run the Programs

**Database Connection Test**
```bash
python test_connection.py
```

**Context Manager Test**
```bash
python test_context.py
```

**Task 1 – CRUD**
```bash
python main.py
```

**Task 2 – Stored Procedure**
```bash
python test_stored_procedure.py
```

**Task 3 – SQL Injection**
```bash
python test_sql_injection.py
```

**Task 4 – Fetch Methods**
```bash
python test_fetch_methods.py
```

**Task 5 – Concurrent Orders**
```bash
python test_concurrent_orders.py
```

## Requirements
- Python 3.12 or later
- Microsoft SQL Server Express
- Microsoft ODBC Driver 18 for SQL Server
- pyodbc Python package

## Test Results

All five tasks were implemented and successfully tested.

- CRUD operations executed successfully.
- Stored procedure transaction and rollback verified.
- SQL injection prevention demonstrated.
- SQL view and fetch methods executed successfully.
- 20 concurrent orders successfully inserted and verified in SQL Server.

## Conclusion

The Order Service Persistence Layer demonstrates reliable database connectivity, transaction handling, secure SQL operations, efficient data retrieval, and concurrent order processing using Python and Microsoft SQL Server.
