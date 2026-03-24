import pandas as pd
import numpy as np
from datetime import datetime, timedelta

np.random.seed(42)

# --- Config ---
n_orders = 2000
start_date = datetime(2025, 1, 1)
end_date = datetime(2025, 12, 31)

categories = {
    "Electronics": ["Wireless Earbuds", "Phone Case", "USB-C Hub", "Portable Charger", "Smartwatch"],
    "Clothing": ["T-Shirt", "Hoodie", "Sneakers", "Baseball Cap", "Joggers"],
    "Home & Kitchen": ["Coffee Maker", "Air Fryer", "Desk Lamp", "Water Bottle", "Cutting Board"],
    "Books": ["Python Crash Course", "Data Science Handbook", "Atomic Habits", "Deep Work", "The Pragmatic Programmer"],
}

# Base prices for each product
base_prices = {
    "Wireless Earbuds": 49.99, "Phone Case": 14.99, "USB-C Hub": 34.99,
    "Portable Charger": 29.99, "Smartwatch": 199.99, "T-Shirt": 24.99,
    "Hoodie": 54.99, "Sneakers": 89.99, "Baseball Cap": 19.99,
    "Joggers": 44.99, "Coffee Maker": 79.99, "Air Fryer": 119.99,
    "Desk Lamp": 39.99, "Water Bottle": 12.99, "Cutting Board": 22.99,
    "Python Crash Course": 39.99, "Data Science Handbook": 49.99,
    "Atomic Habits": 16.99, "Deep Work": 14.99, "The Pragmatic Programmer": 44.99,
}

regions = ["North", "South", "East", "West"]
statuses = ["Completed", "Completed", "Completed", "Completed", "Returned", "Cancelled"]

# --- Generate orders ---
records = []
for i in range(1, n_orders + 1):
    category = np.random.choice(list(categories.keys()))
    product = np.random.choice(categories[category])
    price = round(base_prices[product] * np.random.uniform(0.85, 1.15), 2)
    quantity = np.random.choice([1, 1, 1, 2, 2, 3])
    order_date = start_date + timedelta(days=np.random.randint(0, (end_date - start_date).days))
    region = np.random.choice(regions)
    status = np.random.choice(statuses)
    customer_id = f"CUST-{np.random.randint(1000, 1500)}"

    records.append({
        "order_id": f"ORD-{i:04d}",
        "order_date": order_date.strftime("%Y-%m-%d"),
        "customer_id": customer_id,
        "product": product,
        "category": category,
        "unit_price": price,
        "quantity": quantity,
        "total": round(price * quantity, 2),
        "region": region,
        "status": status,
    })

df = pd.DataFrame(records)
df.to_csv("ecommerce_data.csv", index=False)
print(f"Dataset generated: {len(df)} orders saved to ecommerce_data.csv")
print(f"\nPreview:\n{df.head()}")
print(f"\nColumns: {list(df.columns)}")
print(f"Categories: {df['category'].unique()}")
print(f"Date range: {df['order_date'].min()} to {df['order_date'].max()}")