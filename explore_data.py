import pandas as pd

# --- Load the data ---
df = pd.read_csv("ecommerce_data.csv", parse_dates=["order_date"])

# --- Basic shape ---
print("=" * 50)
print("DATASET OVERVIEW")
print("=" * 50)
print(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")
print(f"\nData types:\n{df.dtypes}")
print(f"\nMissing values:\n{df.isnull().sum()}")

# --- Key business metrics ---
print("\n" + "=" * 50)
print("KEY BUSINESS METRICS")
print("=" * 50)

completed = df[df["status"] == "Completed"]
total_revenue = completed["total"].sum()
avg_order_value = completed["total"].mean()
unique_customers = df["customer_id"].nunique()
return_rate = (df["status"] == "Returned").sum() / len(df) * 100

print(f"Total Revenue (completed orders): ${total_revenue:,.2f}")
print(f"Average Order Value: ${avg_order_value:,.2f}")
print(f"Unique Customers: {unique_customers}")
print(f"Return Rate: {return_rate:.1f}%")

# --- Top products by revenue ---
print("\n" + "=" * 50)
print("TOP 5 PRODUCTS BY REVENUE")
print("=" * 50)
top_products = (
    completed.groupby("product")["total"]
    .sum()
    .sort_values(ascending=False)
    .head()
)
print(top_products.to_string())

# --- Monthly revenue trend ---
print("\n" + "=" * 50)
print("MONTHLY REVENUE TREND")
print("=" * 50)
monthly = (
    completed.groupby(completed["order_date"].dt.to_period("M"))["total"]
    .sum()
)
print(monthly.to_string())