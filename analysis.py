import sqlite3
from pathlib import Path
import pandas as pd

DATA = Path("data")
OUT = Path("output")
OUT.mkdir(exist_ok=True)

def load(name):
    return pd.read_csv(DATA / f"olist_{name}_dataset.csv")

# 1. Load
orders = load("orders")
items = load("order_items")
customers = load("customers")
products = load("products")
reviews = load("order_reviews")
names = pd.read_csv(DATA / "product_category_name_translation.csv")

# 2. Clean: remove duplicates, keep delivered orders, fix dates
orders = orders.drop_duplicates("order_id")
orders = orders[orders["order_status"] == "delivered"].copy()
for col in ["order_purchase_timestamp", "order_delivered_customer_date",
            "order_estimated_delivery_date"]:
    orders[col] = pd.to_datetime(orders[col], errors="coerce")

orders["month"] = orders["order_purchase_timestamp"].dt.strftime("%Y-%m")
delivered = orders["order_delivered_customer_date"]
# compare dates only; leave blank if delivery date is missing
orders["late"] = (delivered.dt.normalize() >
                  orders["order_estimated_delivery_date"].dt.normalize()
                  ).astype(float).where(delivered.notna())

products = products.merge(names, on="product_category_name", how="left")
products["category"] = products["product_category_name_english"].fillna("unknown")

# 3. Combine into one table (one row per item sold)
sales = (items.merge(orders, on="order_id")
              .merge(customers, on="customer_id", how="left")
              .merge(products[["product_id", "category"]], on="product_id", how="left"))
sales = sales.rename(columns={"customer_state": "state"})
sales = sales[["order_id", "month", "customer_unique_id", "state",
               "category", "price", "late"]]

# 4. Run the SQL queries and save each result
con = sqlite3.connect(":memory:")
sales.to_sql("sales", con, index=False)
reviews.to_sql("reviews", con, index=False)

for block in Path("queries.sql").read_text().split("-- name:")[1:]:
    name, query = block.split("\n", 1)
    result = pd.read_sql(query, con)
    result.to_csv(OUT / f"{name.strip()}.csv", index=False)
    print(f"\n{name.strip()}\n{result.head(10).to_string(index=False)}")
