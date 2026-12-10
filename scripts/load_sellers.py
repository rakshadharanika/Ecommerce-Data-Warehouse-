
import pandas as pd
from sqlalchemy import create_engine
from getpass import getpass
from urllib.parse import quote_plus

# Get MySQL password securely
password = quote_plus(getpass("Enter MySQL password: "))

# Connect to MySQL
engine = create_engine(
    f"mysql+pymysql://root:{password}@localhost:3306/ecommerce_dw"
)

print("Connected to MySQL successfully!")

# Read seller CSV file
df = pd.read_csv("data/clean_sellers.csv")

# Select required columns
df = df[
    [
        "seller_id",
        "seller_zip_code_prefix",
        "seller_city",
        "seller_state"
    ]
]

# Clean seller data
df = df.drop_duplicates(subset=["seller_id"])

df["seller_zip_code_prefix"] = pd.to_numeric(
    df["seller_zip_code_prefix"], errors="coerce"
).astype("Int64")

print("Seller data cleaned successfully!")

# Load data into MySQL
with engine.begin() as connection:
    connection.exec_driver_sql("DELETE FROM dim_seller")

    df.to_sql(
        "dim_seller",
        con=connection,
        if_exists="append",
        index=False
    )

# Verify the number of records
with engine.connect() as connection:
    result = connection.exec_driver_sql(
        "SELECT COUNT(*) FROM dim_seller"
    )
    count = result.scalar()

print("Seller data loaded successfully!")
print("Total seller records:", count)
print("SELLER ETL PROCESS COMPLETED!")

engine.dispose()
