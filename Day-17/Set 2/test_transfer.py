
from transfer_service import TransferService

service = TransferService()

def test_manual_transfer():
    print("\n========== MANUAL TRANSACTION TEST ==========")

    print("\nInitial balances:")
    print("Divya:", service.get_balance(1))
    print("Arun:", service.get_balance(2))

    # Successful transfer
    print("\n--- TEST 1: SUCCESSFUL TRANSFER ---")

    service.transfer(1, 2, 500)

    print("Divya:", service.get_balance(1))
    print("Arun:", service.get_balance(2))

    # Insufficient balance
    print("\n--- TEST 2: INSUFFICIENT BALANCE ---")

    try:
        service.transfer(1, 2, 999999)
    except Exception as error:
        print("Expected error:", error)

    # Invalid destination: debit happens first,
    # but credit fails, so rollback must restore sender balance.
    print("\n--- TEST 3: ROLLBACK VERIFICATION ---")

    before = service.get_balance(1)
    print("Balance before:", before)

    try:
        service.transfer(1, 999, 100)
    except Exception as error:
        print("Expected error:", error)

    after = service.get_balance(1)
    print("Balance after:", after)

    if before == after:
        print("ROLLBACK SUCCESSFUL: Balance unchanged!")
    else:
        print("ROLLBACK FAILED!")

def test_stored_procedure():
    print("\n========== STORED PROCEDURE TEST ==========")

    # Successful stored procedure transfer
    print("\n--- TEST 4: PROCEDURE SUCCESS ---")

    service.transfer_using_procedure(2, 1, 250)

    print("Divya:", service.get_balance(1))
    print("Arun:", service.get_balance(2))

    # Insufficient balance
    print("\n--- TEST 5: PROCEDURE FAILURE ---")

    try:
        service.transfer_using_procedure(2, 1, 999999)
    except Exception as error:
        print("Expected error:", error)

if __name__ == "__main__":
    test_manual_transfer()
    test_stored_procedure()