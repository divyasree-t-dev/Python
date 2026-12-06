
IF DB_ID('LearnerDB') IS NULL
    CREATE DATABASE LearnerDB;
GO

USE LearnerDB;
GO

IF OBJECT_ID('dbo.Learners', 'U') IS NULL
BEGIN
    CREATE TABLE dbo.Learners (
        LearnerID INT PRIMARY KEY,
        LearnerName VARCHAR(100) NOT NULL,
        CourseName VARCHAR(100) NOT NULL,
        EnrolmentDate DATE NOT NULL,
        TotalLessons INT NOT NULL,
        CompletedLessons INT NOT NULL
    );
END;
GO

-- Insert 50 sample learners only if they do not already exist.
DECLARE @i INT = 1;

WHILE @i <= 50
BEGIN
    IF NOT EXISTS (
        SELECT 1 FROM dbo.Learners WHERE LearnerID = @i
    )
    BEGIN
        INSERT INTO dbo.Learners (
            LearnerID,
            LearnerName,
            CourseName,
            EnrolmentDate,
            TotalLessons,
            CompletedLessons
        )
        VALUES (
            @i,
            CONCAT('Learner ', @i),
            CASE
                WHEN @i % 3 = 0 THEN 'Python Programming'
                WHEN @i % 3 = 1 THEN 'Data Science'
                ELSE 'Web Development'
            END,
            DATEADD(DAY, -@i, CAST(GETDATE() AS DATE)),
            100,
            (@i * 7) % 101
        );
    END;

    SET @i = @i + 1;
END;
GO

CREATE OR ALTER VIEW dbo.vw_LearnerProgress
AS
SELECT
    LearnerID,
    LearnerName,
    CourseName,
    EnrolmentDate,
    TotalLessons,
    CompletedLessons,
    CAST(
        CompletedLessons * 100.0 /
        NULLIF(TotalLessons, 0)
        AS DECIMAL(5,2)
    ) AS ProgressPercentage
FROM dbo.Learners;
GO

SELECT * FROM dbo.vw_LearnerProgress
ORDER BY LearnerID;
GO
