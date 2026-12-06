
import threading
import queue

from transfer_service import TransferService

transfer_queue = queue.Queue()
service = TransferService()
results = []

def producer(producer_id, requests):
    print(f"Producer {producer_id} started")

    for request in requests:
        transfer_queue.put(request)
        print(f"Producer {producer_id} submitted: {request}")

def database_worker():
    print("Database worker started")

    while True:
        request = transfer_queue.get()

        try:
            if request is None:
                break

            from_account, to_account, amount = request

            try:
                service.transfer(
                    from_account,
                    to_account,
                    amount
                )

                results.append(
                    f"SUCCESS: {from_account} -> {to_account}, {amount}"
                )

            except Exception as error:
                results.append(
                    f"FAILED: {from_account} -> {to_account}, {error}"
                )

        finally:
            transfer_queue.task_done()

    print("Database worker stopped")

def run_queue_demo():
    print("\n========== QUEUE BASED TRANSFERS ==========")

    producer1_requests = [
        (1, 2, 100),
        (2, 1, 50)
    ]

    producer2_requests = [
        (1, 2, 75),
        (2, 1, 25)
    ]

    worker = threading.Thread(target=database_worker)
    worker.start()

    producer1 = threading.Thread(
        target=producer,
        args=(1, producer1_requests)
    )

    producer2 = threading.Thread(
        target=producer,
        args=(2, producer2_requests)
    )

    producer1.start()
    producer2.start()

    producer1.join()
    producer2.join()

    # Wait for all queued transfers to finish
    transfer_queue.join()

    # Stop database worker
    transfer_queue.put(None)
    transfer_queue.join()

    worker.join()

    print("\n========== QUEUE RESULTS ==========")

    for result in results:
        print(result)

    print("\nFinal Balances:")
    print("Divya:", service.get_balance(1))
    print("Arun:", service.get_balance(2))

if __name__ == "__main__":
    run_queue_demo()