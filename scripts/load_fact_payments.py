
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

# Read payment CSV
df = pd.read_csv("data/clean_payments.csv")

# Select required columns
df = df[
    [
        "order_id",
        "payment_sequential",
        "payment_type",
        "payment_installments",
        "payment_value"
    ]
]

# Clean data
df = df.dropna(subset=["order_id", "payment_sequential", "payment_type"])

df = df.drop_duplicates(
    subset=["order_id", "payment_sequential"]
)

df["payment_sequential"] = pd.to_numeric(
    df["payment_sequential"], errors="coerce"
)
df["payment_installments"] = pd.to_numeric(
    df["payment_installments"], errors="coerce"
)
df["payment_value"] = pd.to_numeric(
    df["payment_value"], errors="coerce"
)

df = df.dropna(
    subset=["payment_sequential", "payment_installments", "payment_value"]
)

df["payment_sequential"] = df["payment_sequential"].astype(int)
df["payment_installments"] = df["payment_installments"].astype(int)

print("Payment transaction data cleaned successfully!")

# Load into MySQL
with engine.begin() as connection:
    connection.exec_driver_sql("DELETE FROM fact_payments")

    df.to_sql(
        "fact_payments",
        con=connection,
        if_exists="append",
        index=False
    )

# Verify records
with engine.connect() as connection:
    count = connection.exec_driver_sql(
        "SELECT COUNT(*) FROM fact_payments"
    ).scalar()

print("Payment transactions loaded successfully!")
print("Total payment records:", count)
print("FACT PAYMENTS ETL COMPLETED!")

engine.dispose()
