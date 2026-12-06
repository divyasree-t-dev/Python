
from db_connection import get_connection, get_db_connection


class TransferService:

    def get_balance(self, account_id):
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT Balance FROM Accounts WHERE AccountID = ?",
                (account_id,)
            )
            row = cursor.fetchone()

            if row is None:
                raise ValueError("Account not found.")

            return row[0]

    def transfer(self, from_account, to_account, amount):
        conn = None
        cursor = None

        try:
            if amount <= 0:
                raise ValueError("Amount must be greater than zero.")

            if from_account == to_account:
                raise ValueError("Accounts must be different.")

            conn = get_connection()
            conn.autocommit = True
            cursor = conn.cursor()

            cursor.execute("BEGIN TRANSACTION")

            cursor.execute("""
                UPDATE Accounts
                SET Balance = Balance - ?
                WHERE AccountID = ?
                  AND Balance >= ?
            """, (amount, from_account, amount))

            if cursor.rowcount != 1:
                raise ValueError(
                    "Insufficient balance or invalid sender account."
                )

            cursor.execute("""
                UPDATE Accounts
                SET Balance = Balance + ?
                WHERE AccountID = ?
            """, (amount, to_account))

            if cursor.rowcount != 1:
                raise ValueError("Receiver account not found.")

            cursor.execute("""
                INSERT INTO TransferTransactions
                (FromAccountID, ToAccountID, Amount)
                VALUES (?, ?, ?)
            """, (from_account, to_account, amount))

            cursor.execute("COMMIT TRANSACTION")

            print(
                f"Transfer successful: {from_account} -> "
                f"{to_account}, Amount: {amount}"
            )

            return True

        except Exception:
            if conn is not None and cursor is not None:
                try:
                    cursor.execute("""
                        IF XACT_STATE() <> 0
                            ROLLBACK TRANSACTION
                    """)
                except Exception:
                    pass

            raise

        finally:
            if conn is not None:
                conn.close()

    def transfer_using_procedure(
        self, from_account, to_account, amount
    ):
        conn = None

        try:
            conn = get_connection()
            conn.autocommit = True
            cursor = conn.cursor()

            cursor.execute("""
                DECLARE @Status INT;

                EXEC dbo.usp_TransferFunds
                    @FromAccountID = ?,
                    @ToAccountID = ?,
                    @Amount = ?,
                    @Status = @Status OUTPUT;

                SELECT @Status;
            """, (from_account, to_account, amount))

            status = cursor.fetchone()[0]

            if status == 1:
                print("Stored procedure: Transfer successful!")
                return True

            elif status == 0:
                raise ValueError(
                    "Stored procedure: Insufficient balance."
                )

            else:
                raise RuntimeError(
                    "Stored procedure: Transfer failed and rolled back."
                )

        finally:
            if conn is not None:
                conn.close()
