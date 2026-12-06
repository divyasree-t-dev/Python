/* =========================================
   DAY 17 - SET 1
   ORDER SERVICE PERSISTENCE LAYER
   ========================================= */

IF DB_ID('OrderServiceDB') IS NULL
    CREATE DATABASE OrderServiceDB;
GO

USE OrderServiceDB;
GO


/* =========================================
   1. PRODUCTS TABLE
   ========================================= */

IF OBJECT_ID('dbo.Products', 'U') IS NULL
BEGIN
    CREATE TABLE Products (
        ProductID INT PRIMARY KEY,
        ProductName VARCHAR(100),
        Price DECIMAL(10,2),
        Stock INT NOT NULL
    );
END;
GO

-- Insert products only if they don't exist

IF NOT EXISTS (SELECT 1 FROM Products WHERE ProductID = 101)
    INSERT INTO Products VALUES (101, 'Laptop', 55000, 100);

IF NOT EXISTS (SELECT 1 FROM Products WHERE ProductID = 102)
    INSERT INTO Products VALUES (102, 'Keyboard', 1500, 200);

IF NOT EXISTS (SELECT 1 FROM Products WHERE ProductID = 103)
    INSERT INTO Products VALUES (103, 'Mouse', 800, 150);

IF NOT EXISTS (SELECT 1 FROM Products WHERE ProductID = 104)
    INSERT INTO Products VALUES (104, 'Monitor', 12000, 50);
GO


/* =========================================
   2. ORDERS TABLE
   ========================================= */

IF OBJECT_ID('dbo.Orders', 'U') IS NULL
BEGIN
    CREATE TABLE Orders (
        OrderID INT IDENTITY(1,1) PRIMARY KEY,
        CustomerName VARCHAR(100),
        ProductID INT,
        Quantity INT,
        Status VARCHAR(30) DEFAULT 'Placed',
        OrderDate DATETIME DEFAULT GETDATE(),

        FOREIGN KEY (ProductID)
            REFERENCES Products(ProductID),

        CHECK (Quantity > 0)
    );
END;
GO

/* 3. STORED PROCEDURE */

CREATE OR ALTER PROCEDURE dbo.usp_PlaceOrder
    @CustomerName VARCHAR(100),
    @ProductID INT,
    @Quantity INT
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;

    BEGIN TRY
        BEGIN TRANSACTION;

        -- Reduce stock only if sufficient stock exists
        UPDATE Products
        SET Stock = Stock - @Quantity
        WHERE ProductID = @ProductID
          AND Stock >= @Quantity;

        IF @@ROWCOUNT = 0
        BEGIN
            THROW 50001, 'Insufficient stock or invalid product.', 1;
        END;

        -- Insert order
        INSERT INTO Orders
        (CustomerName, ProductID, Quantity, Status)
        VALUES
        (@CustomerName, @ProductID, @Quantity, 'Placed');

        COMMIT TRANSACTION;

        PRINT 'Order placed successfully.';
    END TRY

    BEGIN CATCH
        IF @@TRANCOUNT > 0
            ROLLBACK TRANSACTION;

        THROW;
    END CATCH
END;
GO

/* 4. ORDER SUMMARY VIEW */

CREATE OR ALTER VIEW dbo.vw_order_summary
AS
SELECT
    o.OrderID,
    o.CustomerName,
    p.ProductName,
    o.Quantity,
    p.Price,
    o.Quantity * p.Price AS TotalAmount,
    o.Status,
    o.OrderDate
FROM Orders o
INNER JOIN Products p
    ON o.ProductID = p.ProductID;
GO

/* 5. VERIFY DATABASE */

SELECT * FROM Products;
SELECT * FROM Orders;
GO