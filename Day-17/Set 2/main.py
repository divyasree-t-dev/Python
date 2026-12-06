
from test_transfer import (
    test_manual_transfer,
    test_stored_procedure
)

from queue_worker import run_queue_demo

def main():
    print("\n########################################")
    print("     BANK TRANSFER SERVICE")
    print("########################################")

    test_manual_transfer()

    test_stored_procedure()

    run_queue_demo()

    print("\nAll bank transfer tests completed!")

if __name__ == "__main__":
    main()