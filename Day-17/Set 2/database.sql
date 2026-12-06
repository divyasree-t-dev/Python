
IF DB_ID('BankTransferDB') IS NULL
    CREATE DATABASE BankTransferDB;
GO

USE BankTransferDB;
GO

IF OBJECT_ID('dbo.TransferTransactions', 'U') IS NULL
BEGIN
    CREATE TABLE dbo.TransferTransactions (
        TransferID INT IDENTITY(1,1) PRIMARY KEY,
        FromAccountID INT NOT NULL,
        ToAccountID INT NOT NULL,
        Amount DECIMAL(18,2) NOT NULL,
        TransferDate DATETIME2 DEFAULT SYSDATETIME()
    );
END;
GO

IF OBJECT_ID('dbo.Accounts', 'U') IS NULL
BEGIN
    CREATE TABLE dbo.Accounts (
        AccountID INT PRIMARY KEY,
        AccountHolder VARCHAR(100) NOT NULL,
        Balance DECIMAL(18,2) NOT NULL
            CHECK (Balance >= 0)
    );
END;
GO

-- Insert sample accounts only if they do not exist
IF NOT EXISTS (SELECT 1 FROM Accounts WHERE AccountID = 1)
    INSERT INTO Accounts VALUES (1, 'Divya', 10000.00);

IF NOT EXISTS (SELECT 1 FROM Accounts WHERE AccountID = 2)
    INSERT INTO Accounts VALUES (2, 'Arun', 5000.00);

IF NOT EXISTS (SELECT 1 FROM Accounts WHERE AccountID = 3)
    INSERT INTO Accounts VALUES (3, 'Priya', 7500.00);
GO

-- Stored Procedure with OUTPUT status
CREATE OR ALTER PROCEDURE dbo.usp_TransferFunds
    @FromAccountID INT,
    @ToAccountID INT,
    @Amount DECIMAL(18,2),
    @Status INT OUTPUT
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;

    SET @Status = -1;

    BEGIN TRY
        IF @Amount <= 0
            THROW 50001, 'Transfer amount must be positive.', 1;

        IF @FromAccountID = @ToAccountID
            THROW 50002, 'Source and destination must be different.', 1;

        BEGIN TRANSACTION;

        -- Debit sender
        UPDATE Accounts
        SET Balance = Balance - @Amount
        WHERE AccountID = @FromAccountID
          AND Balance >= @Amount;

        IF @@ROWCOUNT = 0
        BEGIN
            ROLLBACK TRANSACTION;
            SET @Status = 0;
            RETURN;
        END;

        -- Credit receiver
        UPDATE Accounts
        SET Balance = Balance + @Amount
        WHERE AccountID = @ToAccountID;

        IF @@ROWCOUNT = 0
            THROW 50003, 'Destination account not found.', 1;

        -- Record transaction
        INSERT INTO TransferTransactions
            (FromAccountID, ToAccountID, Amount)
        VALUES
            (@FromAccountID, @ToAccountID, @Amount);

        COMMIT TRANSACTION;
        SET @Status = 1;
    END TRY

    BEGIN CATCH
        IF XACT_STATE() <> 0
            ROLLBACK TRANSACTION;

        SET @Status = -1;
    END CATCH
END;
GO

-- Verify initial database
SELECT * FROM Accounts;
GO