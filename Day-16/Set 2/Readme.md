# Day 16 – Set 2: Server Log Analytics

## Project Overview
A Python-based Server Log Analytics System that processes application logs to identify error trends, calculate service-wise statistics, and compare different Python data-processing techniques.

## Technologies Used
- Python 3.13
- Generators
- itertools (`groupby`, `chain`, `islice`)
- collections (`defaultdict`)
- functools (`reduce`)
- Comprehensions
- tracemalloc
- time

## Project Structure

```text
Set2_Server_Log_Analytics/
│
├── main.py
├── server.log
├── comparison_note.txt
└── README.md
```

## Tasks Implemented

### Task 1 – Lazy Log Processing
- Implemented a generator to read log records lazily.
- Parsed application log records.
- Handled malformed lines without stopping execution.

### Task 2 – Error Analytics
- Used `itertools.groupby()` to calculate error counts per hour.
- Used `chain()` to combine grouped error records.
- Used `islice()` to display the first 10 errors.

### Task 3 – Service Analytics
- Used `defaultdict(list)` to group errors by service.
- Used dictionary comprehension to calculate average response time per service.

### Task 4 – Maximum Response Time
- Used `functools.reduce()` to calculate maximum response time.
- Compared the result with Python's built-in `max()` function.

### Task 5 – Performance Comparison
- Compared comprehension-based filtering with an explicit loop.
- Tested both methods using 100,000 log lines.
- Measured execution time and peak memory using `time` and `tracemalloc`.

## Generated Files

| File | Description |
|---|---|
| `main.py` | Complete Python implementation |
| `server.log` | Sample application logs |
| `comparison_note.txt` | Performance comparison report |

## How to Run

```bash
python main.py
```

The program automatically generates the sample log file, performs all analytics, and creates the comparison report.

## Comparison Note

**List Comprehension:**
- Shorter and more concise.
- Suitable for simple filtering.
- Easy to read for straightforward operations.

**Explicit Loop:**
- Easier to debug.
- Suitable for complex conditions.
- Allows additional processing steps.

Both methods create a result list and have similar memory requirements for this task. A generator expression can reduce memory usage when results are consumed lazily.

## Learning Outcomes
Gained practical experience in lazy log processing, generators, itertools, defaultdict, reduce, performance measurement, and functional data processing.
