
import csv
import random
import tracemalloc
import time

from collections import defaultdict
from itertools import groupby, chain, islice
from functools import reduce
from datetime import datetime, timedelta


# ============================================================
# TASK 1: GENERATE SAMPLE SERVER LOG
# ============================================================

def generate_sample_logs():

    random.seed(42)

    levels = ["INFO", "WARNING", "ERROR", "CRITICAL"]
    services = ["Authentication", "Payment", "Order", "Inventory"]

    start_time = datetime(2026, 12, 3, 9, 0, 0)

    with open("server.log", "w", encoding="utf-8") as file:

        for i in range(1, 201):

            log_time = start_time + timedelta(minutes=random.randint(0, 300))

            level = random.choice(levels)
            service = random.choice(services)
            response_time = random.randint(50, 2000)

            message = f"Request_{i}_processed"

            line = (
                f"{log_time.isoformat()}|{level}|"
                f"{service}|{response_time}|{message}\n"
            )

            file.write(line)

            # Add malformed lines
            if i % 50 == 0:
                file.write("INVALID LOG RECORD\n")


# ============================================================
# TASK 1: GENERATOR TO READ LOG FILE LAZILY
# ============================================================

def read_logs(filename, malformed_lines):

    with open(filename, "r", encoding="utf-8") as file:

        for line_number, line in enumerate(file, start=1):

            try:
                parts = line.strip().split("|")

                if len(parts) != 5:
                    raise ValueError("Incorrect number of fields")

                record = {
                    "timestamp": datetime.fromisoformat(parts[0]),
                    "level": parts[1],
                    "service": parts[2],
                    "response_time": int(parts[3]),
                    "message": parts[4]
                }

                yield record

            except (ValueError, IndexError) as error:

                malformed_lines.append(line_number)

                print(
                    f"Malformed line {line_number} skipped: {error}"
                )


# ============================================================
# TASK 2: ERROR COUNTS PER HOUR
# ============================================================

def analyze_errors(records):

    errors = [
        record for record in records
        if record["level"] in ["ERROR", "CRITICAL"]
    ]

    # Sort records by hour before groupby
    sorted_errors = sorted(
        errors,
        key=lambda record: record["timestamp"].strftime("%Y-%m-%d %H")
    )

    print("\nERROR COUNTS PER HOUR")
    print("-" * 45)

    error_groups = []

    for hour, group in groupby(
        sorted_errors,
        key=lambda record: record["timestamp"].strftime("%Y-%m-%d %H")
    ):

        group_records = list(group)

        error_groups.append(group_records)

        print(f"{hour} : {len(group_records)} errors")

    # Flatten groups using chain
    all_errors = chain.from_iterable(error_groups)

    # Get first 10 errors using islice
    first_ten_errors = list(islice(all_errors, 10))

    print("\nFIRST 10 ERRORS")
    print("-" * 45)

    for record in first_ten_errors:

        print(
            record["timestamp"],
            record["service"],
            record["level"],
            record["message"]
        )

    return errors


# ============================================================
# TASK 3: DEFAULTDICT GROUPING BY SERVICE
# ============================================================

def service_analytics(records):

    service_errors = defaultdict(list)

    for record in records:

        if record["level"] in ["ERROR", "CRITICAL"]:

            service_errors[record["service"]].append(record)

    print("\nERRORS GROUPED BY SERVICE")
    print("-" * 45)

    for service, errors in service_errors.items():

        print(f"{service}: {len(errors)} errors")

    # Dictionary comprehension for average response time
    service_times = defaultdict(list)

    for record in records:

        service_times[record["service"]].append(
            record["response_time"]
        )

    average_response = {
        service: sum(times) / len(times)
        for service, times in service_times.items()
    }

    print("\nAVERAGE RESPONSE TIME PER SERVICE")
    print("-" * 45)

    for service, average in average_response.items():

        print(f"{service}: {average:.2f} ms")

    return service_errors, average_response


# ============================================================
# TASK 4: REDUCE VS BUILT-IN MAX
# ============================================================

def response_time_analysis(records):

    response_times = [
        record["response_time"]
        for record in records
    ]

    # Using functools.reduce
    maximum_reduce = reduce(
        lambda a, b: a if a > b else b,
        response_times
    )

    # Using built-in max
    maximum_builtin = max(response_times)

    print("\nMAXIMUM RESPONSE TIME")
    print("-" * 45)

    print(f"Using reduce(): {maximum_reduce} ms")
    print(f"Using max():    {maximum_builtin} ms")

    print(
        "Both methods produce the same result:",
        maximum_reduce == maximum_builtin
    )


# ============================================================
# TASK 5: COMPREHENSION VS EXPLICIT LOOP
# ============================================================

def comprehension_filter(lines):

    return [
        line for line in lines
        if "|ERROR|" in line or "|CRITICAL|" in line
    ]


def loop_filter(lines):

    result = []

    for line in lines:

        if "|ERROR|" in line or "|CRITICAL|" in line:

            result.append(line)

    return result


def measure_performance(function, lines):

    tracemalloc.start()

    start = time.perf_counter()

    result = function(lines)

    execution_time = time.perf_counter() - start

    current, peak = tracemalloc.get_traced_memory()

    tracemalloc.stop()

    return result, execution_time, peak / 1024


def performance_comparison():

    print("\nCOMPREHENSION VS EXPLICIT LOOP")
    print("-" * 55)

    # Generate 100,000 sample log lines
    levels = ["INFO", "WARNING", "ERROR", "CRITICAL"]

    random.seed(42)

    sample_lines = [
        f"2026-12-03 10:00:00|{random.choice(levels)}|Payment|500|Request"
        for _ in range(100000)
    ]

    # Comprehension performance
    comp_result, comp_time, comp_memory = measure_performance(
        comprehension_filter,
        sample_lines
    )

    # Explicit loop performance
    loop_result, loop_time, loop_memory = measure_performance(
        loop_filter,
        sample_lines
    )

    print(f"Total log lines: {len(sample_lines)}")

    print("\nComprehension:")
    print(f"Errors found: {len(comp_result)}")
    print(f"Execution time: {comp_time:.6f} seconds")
    print(f"Peak memory: {comp_memory:.2f} KB")

    print("\nExplicit Loop:")
    print(f"Errors found: {len(loop_result)}")
    print(f"Execution time: {loop_time:.6f} seconds")
    print(f"Peak memory: {loop_memory:.2f} KB")

    print("\nComparison:")
    print("Both methods produce the same result:",
          comp_result == loop_result)

    print(
        "\nNote: Execution time and memory depend on the system."
    )

    # Save comparison note
    with open(
        "comparison_note.txt",
        "w",
        encoding="utf-8"
    ) as file:

        file.write("COMPREHENSION VS EXPLICIT LOOP\n")
        file.write("=" * 40 + "\n")

        file.write(f"Total lines: {len(sample_lines)}\n")

        file.write("\nComprehension:\n")
        file.write(f"Errors found: {len(comp_result)}\n")
        file.write(f"Time: {comp_time:.6f} seconds\n")
        file.write(f"Peak memory: {comp_memory:.2f} KB\n")

        file.write("\nExplicit Loop:\n")
        file.write(f"Errors found: {len(loop_result)}\n")
        file.write(f"Time: {loop_time:.6f} seconds\n")
        file.write(f"Peak memory: {loop_memory:.2f} KB\n")

        file.write("\nComparison:\n")
        file.write(
            "Comprehensions are concise and readable for "
            "simple filtering.\n"
        )

        file.write(
            "Explicit loops are easier to debug and better "
            "for complex processing.\n"
        )


# ============================================================
# MAIN FUNCTION
# ============================================================

if __name__ == "__main__":

    print("=" * 60)
    print("SERVER LOG ANALYTICS SYSTEM")
    print("=" * 60)

    # Generate sample logs
    generate_sample_logs()

    print("\nSample server.log generated successfully.")

    # Read logs using generator
    malformed_lines = []

    records = list(read_logs("server.log", malformed_lines))

    print(f"\nTotal valid records: {len(records)}")
    print(f"Malformed records: {len(malformed_lines)}")

    # Task 2
    errors = analyze_errors(records)

    # Task 3
    service_analytics(records)

    # Task 4
    response_time_analysis(records)

    # Task 5
    performance_comparison()

    print("\nGenerated Files:")
    print("1. server.log")
    print("2. comparison_note.txt")

    print("\nServer Log Analytics Completed Successfully!")
