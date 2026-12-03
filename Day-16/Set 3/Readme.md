# Day 16 – Set 3: Sales Analytics and SQL Reconciliation

## Project Overview

A Python-based Sales Analytics System that processes retail sales data, performs business analytics, handles data quality issues, and prepares equivalent SQL Server queries for reconciliation.

## Technologies Used
- Python 3.13
- CSV module
- Collections (`Counter`, `defaultdict`)
- itertools (`groupby`)
- Statistics (`mean`)
- Generator expressions
- Dictionary and list comprehensions
- SQL Server

## Project Structure

```text
Set3_Sales_Analytics/
│
├── main.py
├── sales.csv
├── results.csv
├── sql_queries.sql
├── reconciliation_note.txt
└── README.md
```

## Tasks Implemented

### Task 1 – Six Analytics Functions
1. Revenue per category using Counter.
2. Top-N customers by revenue.
3. High-value and low-value order partitioning.
4. Month-wise sales using itertools.groupby.
5. Repeat customer identification.
6. Average basket value using generator expressions.

### Task 2 – Statistical and Multi-level Grouping
- Used statistics.mean to calculate average basket value.
- Implemented nested dictionary comprehensions.
- Grouped sales data by region and city.
- Calculated order counts for each city.

### Task 3 – Data Quality Exception
- Created custom DataQualityError.
- Detected missing and invalid prices.
- Handled invalid records without stopping the pipeline.
- Continued processing valid records.

### Task 4 – SQL Reconciliation
- Prepared equivalent SQL Server queries for all six analytics.
- Generated a Python results CSV.
- Created a reconciliation report.
- Identified potential differences caused by NULL values, rounding, sorting and grouping.

### Task 5 – Loop vs Comprehension
**Comprehensions:**
- Concise and readable.
- Suitable for simple filtering and transformations.

**Plain Loops:**
- Better for complex conditions.
- Easier to debug.
- Suitable for exception handling and multiple processing steps.

## Generated Files

| File | Description |
|---|---|
| sales.csv | Sample retail sales data |
| results.csv | Python analytics results |
| sql_queries.sql | Equivalent SQL Server queries |
| reconciliation_note.txt | Python vs SQL comparison report |

## How to Run

```bash
python main.py
```

The program automatically generates the sample dataset, validates records, performs analytics and creates the reports.

## Learning Outcomes

Gained practical experience in functional data processing, Python comprehensions, generators, itertools, Counter, statistics, custom exceptions, SQL reconciliation and data quality management.
