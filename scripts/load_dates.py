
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

# Read orders CSV file
df = pd.read_csv("data/clean_orders.csv")

# Convert purchase timestamp into date
df["order_purchase_timestamp"] = pd.to_datetime(
    df["order_purchase_timestamp"],
    errors="coerce"
)

# Remove missing dates
df = df.dropna(subset=["order_purchase_timestamp"])

# Extract unique purchase dates
dates = pd.DataFrame()

dates["date_id"] = (
    df["order_purchase_timestamp"].dt.normalize()
)

dates = dates.drop_duplicates().sort_values("date_id")

# Extract date information
dates["year"] = dates["date_id"].dt.year
dates["month"] = dates["date_id"].dt.month
dates["day"] = dates["date_id"].dt.day
dates["weekday"] = dates["date_id"].dt.dayofweek
dates["month_name"] = dates["date_id"].dt.month_name()

# Convert date_id to Python date
dates["date_id"] = dates["date_id"].dt.date

print("Date data cleaned successfully!")

# Load data into MySQL
with engine.begin() as connection:
    connection.exec_driver_sql("DELETE FROM dim_date")

    dates.to_sql(
        "dim_date",
        con=connection,
        if_exists="append",
        index=False
    )

# Verify records
with engine.connect() as connection:
    result = connection.exec_driver_sql(
        "SELECT * FROM dim_date ORDER BY date_id LIMIT 5"
    )

    print("\nFirst 5 date records:")
    for row in result:
        print(row)

    count = connection.exec_driver_sql(
        "SELECT COUNT(*) FROM dim_date"
    ).scalar()

print("\nTotal date records:", count)
print("DATE ETL PROCESS COMPLETED!")

engine.dispose()
