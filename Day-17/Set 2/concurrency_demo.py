
import threading
import time
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
from time import perf_counter

# ==========================================
# PART 1: RACE CONDITION WITHOUT LOCK
# ==========================================

balance = 0

def unsafe_update():
    global balance

    for _ in range(1000):
        current = balance
        time.sleep(0)
        balance = current + 1

def demonstrate_race_condition():
    global balance

    print("\n========== RACE CONDITION ==========")

    balance = 0

    t1 = threading.Thread(target=unsafe_update)
    t2 = threading.Thread(target=unsafe_update)

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    print("Expected balance:", 2000)
    print("Actual balance:", balance)

# ==========================================
# PART 2: RACE CONDITION WITH LOCK
# ==========================================

balance = 0
lock = threading.Lock()

def safe_update():
    global balance

    for _ in range(1000):
        with lock:
            current = balance
            time.sleep(0)
            balance = current + 1

def demonstrate_lock():
    global balance

    print("\n========== THREADING LOCK ==========")

    balance = 0

    t1 = threading.Thread(target=safe_update)
    t2 = threading.Thread(target=safe_update)

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    print("Expected balance:", 2000)
    print("Actual balance:", balance)

# ==========================================
# PART 3: THREAD VS PROCESS EXECUTOR
# ==========================================

def io_task(task_id=None):
    time.sleep(0.05)
    return "I/O completed"

def cpu_task(limit):
    count = 0

    for number in range(2, limit):
        is_prime = True

        for divisor in range(2, int(number ** 0.5) + 1):
            if number % divisor == 0:
                is_prime = False
                break

        if is_prime:
            count += 1

    return count

def measure_executor(executor_class, function, arguments):
    start = perf_counter()

    with executor_class(max_workers=4) as executor:
        results = list(
            executor.map(function, arguments)
        )

    return perf_counter() - start, results

def compare_executors():
    print("\n========== EXECUTOR COMPARISON ==========")

    # I/O-bound tasks
    io_arguments = [None] * 8

    thread_io_time, _ = measure_executor(
        ThreadPoolExecutor, io_task, io_arguments
    )

    process_io_time, _ = measure_executor(
        ProcessPoolExecutor, io_task, io_arguments
    )

    # CPU-bound tasks
    cpu_arguments = [12000] * 4

    thread_cpu_time, _ = measure_executor(
        ThreadPoolExecutor, cpu_task, cpu_arguments
    )

    process_cpu_time, _ = measure_executor(
        ProcessPoolExecutor, cpu_task, cpu_arguments
    )

    print("\nTiming Results:")
    print("-" * 65)
    print(f"{'Task':<20}{'Thread Pool':<20}{'Process Pool':<20}")
    print("-" * 65)

    print(
        f"{'I/O-bound':<20}"
        f"{thread_io_time:.4f} sec{'':<10}"
        f"{process_io_time:.4f} sec"
    )

    print(
        f"{'CPU-bound':<20}"
        f"{thread_cpu_time:.4f} sec{'':<10}"
        f"{process_cpu_time:.4f} sec"
    )

    print("-" * 65)

if __name__ == "__main__":
    demonstrate_race_condition()
    demonstrate_lock()
    compare_executors()