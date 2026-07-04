from faker import Faker
import pandas as pd
import random
import os

fake = Faker()
random.seed(42)

os.makedirs("data/raw", exist_ok=True)

# ---------------- Customers ----------------
customers = []
for i in range(1, 201):
    customers.append({
        "customer_id": i,
        "customer_name": fake.name(),
        "email": fake.email(),
        "city": fake.city(),
        "country": "India"
    })

customers[10]["customer_id"] = 5      # Duplicate ID
customers[20]["city"] = None          # Missing city

pd.DataFrame(customers).to_csv("data/raw/customers.csv", index=False)

# ---------------- Plans ----------------
plans = pd.DataFrame([
    [1, "Basic", 499],
    [2, "Standard", 999],
    [3, "Premium", 1999],
    [4, "Enterprise", 4999],
    [5, "Student", 299]
], columns=["plan_id", "plan_name", "monthly_fee"])

plans.to_csv("data/raw/plans.csv", index=False)

# ---------------- Subscriptions ----------------
subscriptions = []

for i in range(1, 251):
    subscriptions.append({
        "subscription_id": i,
        "customer_id": random.randint(1, 200),
        "plan_id": random.randint(1, 5),
        "status": random.choice(["Active", "Cancelled"]),
        "start_date": fake.date_between(start_date="-2y", end_date="-30d")
    })

subscriptions[15]["customer_id"] = 9999  # Invalid FK

pd.DataFrame(subscriptions).to_csv(
    "data/raw/subscriptions.csv",
    index=False
)

# ---------------- Payments ----------------
payments = []

for i in range(1, 501):
    amount = random.choice([299, 499, 999, 1999, 4999])

    payments.append({
        "payment_id": i,
        "subscription_id": random.randint(1, 250),
        "amount": amount,
        "payment_status": random.choice(
            ["Success", "Failed", "Pending"]
        ),
        "payment_date": fake.date_between(start_date="-1y", end_date="today")
    })

payments[25]["amount"] = -499          # Refund
payments[30]["payment_id"] = 10        # Duplicate payment ID

pd.DataFrame(payments).to_csv(
    "data/raw/payments.csv",
    index=False
)

print("Sample datasets generated successfully.")