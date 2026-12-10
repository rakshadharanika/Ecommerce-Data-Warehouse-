
import pandas as pd
from sqlalchemy import create_engine
from getpass import getpass
from urllib.parse import quote_plus

# Connect to MySQL
password = quote_plus(getpass("Enter MySQL password: "))

engine = create_engine(
    f"mysql+pymysql://root:{password}@localhost:3306/ecommerce_dw"
)

print("Connected to MySQL successfully!")

# Read CSV files
items = pd.read_csv("data/clean_order_items.csv")
orders = pd.read_csv("data/clean_orders.csv")

print("CSV files loaded successfully!")

# Select required order columns
orders = orders[
    [
        "order_id",
        "customer_id",
        "order_purchase_timestamp"
    ]
]

# Convert purchase timestamp
orders["order_purchase_timestamp"] = pd.to_datetime(
    orders["order_purchase_timestamp"],
    errors="coerce"
)

# Remove invalid order records
orders = orders.dropna(
    subset=[
        "order_id",
        "customer_id",
        "order_purchase_timestamp"
    ]
)

# Merge order items with order information
df = items.merge(
    orders,
    on="order_id",
    how="inner",
    validate="many_to_one"
)

# Create purchase date
df["date_id"] = (
    df["order_purchase_timestamp"].dt.date
)

# Each order item represents one product item
df["quantity"] = 1

# Payment details are stored separately in fact_payments
df["payment_type"] = None

# Select final fact_sales columns
df = df[
    [
        "order_id",
        "order_item_id",
        "customer_id",
        "product_id",
        "date_id",
        "payment_type",
        "seller_id",
        "price",
        "freight_value",
        "quantity"
    ]
]

# Clean data
df = df.drop_duplicates(
    subset=["order_id", "order_item_id"]
)

df = df.dropna(
    subset=[
        "order_id",
        "order_item_id",
        "customer_id",
        "product_id",
        "date_id",
        "seller_id",
        "price",
        "freight_value"
    ]
)

df["order_item_id"] = df["order_item_id"].astype(int)
df["price"] = pd.to_numeric(df["price"], errors="coerce")
df["freight_value"] = pd.to_numeric(
    df["freight_value"], errors="coerce"
)

df = df.dropna(subset=["price", "freight_value"])

print("Sales data cleaned successfully!")
print("Total sales rows to load:", len(df))

# Load data into MySQL
with engine.begin() as connection:

    connection.exec_driver_sql(
        "DELETE FROM fact_sales"
    )

    df.to_sql(
        "fact_sales",
        con=connection,
        if_exists="append",
        index=False
    )

# Verify loaded records
with engine.connect() as connection:

    count = connection.exec_driver_sql(
        "SELECT COUNT(*) FROM fact_sales"
    ).scalar()

    total_sales = connection.exec_driver_sql(
        "SELECT SUM(price) FROM fact_sales"
    ).scalar()

    print("\nFact Sales Summary")
    print("------------------")
    print("Total sales records:", count)
    print("Total product sales value:", total_sales)

print("\nFACT SALES ETL PROCESS COMPLETED!")

engine.dispose()
