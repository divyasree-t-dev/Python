# Set 2 – Bank Transfer Service with Concurrency

## Overview

This project implements a Bank Transfer Service using Python and Microsoft SQL Server. It demonstrates safe concurrent balance updates, database transactions, rollback handling, stored procedures, thread and process execution, and queue-based database operations.

## Technologies Used

- Python 3.12
- Microsoft SQL Server Express
- pyodbc
- ODBC Driver 18 for SQL Server
- threading and Lock
- ThreadPoolExecutor
- ProcessPoolExecutor
- queue.Queue
- SQL Transactions and Stored Procedures

## Project Structure

```text
Set 2/
│
├── database.sql
├── db_connection.py
├── transfer_service.py
├── test_transfer.py
├── concurrency_demo.py
├── queue_worker.py
├── main.py
├── requirements.txt
└── README.md
```

## Tasks Implemented

### Task 1 – Race Condition and Thread Synchronization

- Demonstrated race conditions using a shared in-memory balance.
- Used multiple threads to update the shared balance.
- Implemented `threading.Lock` to protect critical sections.
- Verified that the final balance is correct when using a lock.

### Task 2 – ThreadPoolExecutor vs ProcessPoolExecutor

- Compared thread-based and process-based execution.
- Tested I/O-bound and CPU-bound operations.
- Recorded execution times.
- Explained the impact of the CPython Global Interpreter Lock (GIL).

### Task 3 – Database Transaction Management

- Implemented a `TransferService` using pyodbc.
- Performed debit and credit operations inside a transaction.
- Committed successful transfers.
- Rolled back transactions when any operation failed.
- Verified that sender balances remain unchanged after failed transfers.

### Task 4 – Stored Procedure with OUTPUT Parameter

- Implemented `usp_TransferFunds`.
- Used an OUTPUT status parameter to indicate success or failure.
- Handled insufficient balance and invalid account errors.
- Implemented transaction rollback inside the stored procedure.
- Handled stored procedure status in Python.

### Task 5 – Queue-Based Database Processing

- Used `queue.Queue` for transfer request management.
- Created multiple producer threads.
- Implemented a database worker to process queued transfers.
- Used `task_done()` and `join()` for queue synchronization.

## Database Configuration

Database: `BankTransferDB`

Tables:
- Accounts
- TransferTransactions

Stored Procedure:
- `usp_TransferFunds`

## Installation and Setup

### 1. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 2. Create the Database

```bash
sqlcmd -S "tcp:localhost,1433" -E -C -i "database.sql"
```

### 3. Run the Programs

**Concurrency and GIL Demonstration**

```bash
python concurrency_demo.py
```

**Database Transfer and Rollback Tests**

```bash
python test_transfer.py
```

**Queue-Based Transfer Processing**

```bash
python queue_worker.py
```

**Run Main Program**

```bash
python main.py
```

## Test Results

The implementation is designed to verify:

- Race conditions in shared balance updates.
- Correct balance updates using `threading.Lock`.
- Execution-time comparison between thread and process pools.
- Successful bank transfers.
- Transaction rollback when a transfer fails.
- Stored procedure status handling.
- Queue-based processing using producer threads and a database worker.

## Conclusion

The Bank Transfer Service demonstrates concurrency management, thread synchronization, database transaction safety, stored procedure execution, and queue-based processing using Python and Microsoft SQL Server.
