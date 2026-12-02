from functools import reduce, partial
from datetime import date

# ============================================================
# TASK 1: ORDER VALIDATION RULES
# ============================================================

def valid_amount(order):
    return order["amount"] > 0


def valid_pincode(order):
    return len(order["pincode"]) == 6 and order["pincode"].isdigit()


def stock_available(order):
    return order["stock"] > 0


def coupon_not_expired(order):
    return order["coupon_expiry"] >= date.today()


def payment_allowed(order):
    return order["payment_mode"] in ["UPI", "Card", "NetBanking"]


# ============================================================
# TASK 2: COMBINE VALIDATION RULES
# ============================================================

def and_(*rules):
    return lambda order: all(rule(order) for rule in rules)


def or_(*rules):
    return lambda order: any(rule(order) for rule in rules)


def negate(rule):
    return lambda order: not rule(order)


validate_order = and_(
    valid_amount,
    valid_pincode,
    stock_available,
    coupon_not_expired,
    payment_allowed
)


# Sample orders
orders = [
    {"id": 101, "amount": 1000, "pincode": "600001", "stock": 5,
     "coupon_expiry": date(2027, 1, 1), "payment_mode": "UPI"},

    {"id": 102, "amount": 0, "pincode": "600002", "stock": 3,
     "coupon_expiry": date(2027, 1, 1), "payment_mode": "Card"},

    {"id": 103, "amount": 2500, "pincode": "600003", "stock": 0,
     "coupon_expiry": date(2027, 1, 1), "payment_mode": "UPI"},

    {"id": 104, "amount": 1500, "pincode": "123", "stock": 4,
     "coupon_expiry": date(2027, 1, 1), "payment_mode": "Card"},

    {"id": 105, "amount": 3000, "pincode": "600005", "stock": 2,
     "coupon_expiry": date(2025, 1, 1), "payment_mode": "UPI"},

    {"id": 106, "amount": 2000, "pincode": "600006", "stock": 8,
     "coupon_expiry": date(2027, 1, 1), "payment_mode": "Cash"},

    {"id": 107, "amount": 4500, "pincode": "600007", "stock": 10,
     "coupon_expiry": date(2027, 1, 1), "payment_mode": "Card"},

    {"id": 108, "amount": 500, "pincode": "600008", "stock": 1,
     "coupon_expiry": date(2027, 1, 1), "payment_mode": "UPI"},

    {"id": 109, "amount": -100, "pincode": "600009", "stock": 5,
     "coupon_expiry": date(2027, 1, 1), "payment_mode": "UPI"},

    {"id": 110, "amount": 1800, "pincode": "600010", "stock": 3,
     "coupon_expiry": date(2027, 1, 1), "payment_mode": "NetBanking"}
]


valid_orders = list(filter(validate_order, orders))

print("\n========== ORDER VALIDATION ==========")
print("Total Orders:", len(orders))
print("Valid Orders:", len(valid_orders))
print("Invalid Orders:", len(orders) - len(valid_orders))

for order in valid_orders:
    print("Order ID:", order["id"])


# Demonstrating OR and NOT helpers
print("\nOR helper:", or_(valid_amount, stock_available)(orders[0]))
print("Negate helper:", negate(valid_amount)(orders[0]))


# ============================================================
# TASK 3: MAP AND REDUCE
# ============================================================

amounts = list(map(lambda order: order["amount"], valid_orders))

total_payable = reduce(lambda a, b: a + b, amounts, 0)

highest_order = reduce(
    lambda a, b: a if a > b else b,
    amounts,
    0
)

print("\n========== ORDER AMOUNT SUMMARY ==========")
print("Total Payable:", total_payable)
print("Highest Order Value:", highest_order)


# ============================================================
# TASK 4: PARTIAL - STATE TAX CALCULATORS
# ============================================================

def calculate_tax(amount, tax_rate):
    return amount * tax_rate / 100


tamil_nadu_tax = partial(calculate_tax, tax_rate=5)
karnataka_tax = partial(calculate_tax, tax_rate=8)
kerala_tax = partial(calculate_tax, tax_rate=6)

sample_amount = 1000

print("\n========== STATE TAX CALCULATORS ==========")
print("Tamil Nadu Tax:", tamil_nadu_tax(sample_amount))
print("Karnataka Tax:", karnataka_tax(sample_amount))
print("Kerala Tax:", kerala_tax(sample_amount))


# ============================================================
# TASK 5: NONE HANDLING AND WALRUS OPERATOR
# ============================================================

def find_order_by_id(order_id, order_list):
    for order in order_list:
        if order["id"] == order_id:
            return order

    return None


print("\n========== ORDER SEARCH ==========")

if (found_order := find_order_by_id(101, orders)) is not None:
    print("Order Found:", found_order["id"])
else:
    print("Order Not Found")

if (missing_order := find_order_by_id(999, orders)) is not None:
    print("Order Found:", missing_order["id"])
else:
    print("Order Not Found")


# ============================================================
# PROGRAM COMPLETED
# ============================================================

print("\nOrder Validation System Completed Successfully!")
