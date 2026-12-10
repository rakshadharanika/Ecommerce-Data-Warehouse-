
import pandas as pd
from sqlalchemy import create_engine
from getpass import getpass
from urllib.parse import quote_plus

# Get MySQL password
password = quote_plus(getpass("Enter MySQL password: "))

# Connect to MySQL
engine = create_engine(
    f"mysql+pymysql://root:{password}@localhost:3306/ecommerce_dw"
)

print("Connected to MySQL successfully!")

# Read payment CSV file
df = pd.read_csv("data/clean_payments.csv")

# Select payment type
df = df[["payment_type"]]

# Remove empty payment types
df = df.dropna(subset=["payment_type"])

# Remove duplicate payment types
df = df.drop_duplicates()

# Create payment descriptions
df["payment_description"] = (
    df["payment_type"]
    .str.replace("_", " ")
    .str.title()
)

print("Payment data cleaned successfully!")

# Load data into MySQL
with engine.begin() as connection:
    connection.exec_driver_sql("DELETE FROM dim_payment")

    df.to_sql(
        "dim_payment",
        con=connection,
        if_exists="append",
        index=False
    )

# Verify records
with engine.connect() as connection:
    result = connection.exec_driver_sql(
        "SELECT * FROM dim_payment"
    )

    print("\nPayment records:")
    for row in result:
        print(row)

print("\nTotal payment types:", len(df))
print("PAYMENT ETL PROCESS COMPLETED!")

engine.dispose()
