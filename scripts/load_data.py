
import pandas as pd
from sqlalchemy import create_engine, text
from urllib.parse import quote_plus
import getpass

# --------------------------------
# 1. MySQL CONNECTION DETAILS
# --------------------------------

username = "root"
password = getpass.getpass("Enter MySQL password: ")
host = "localhost"
database = "ecommerce_dw"

# --------------------------------
# 2. CONNECT PYTHON TO MYSQL
# --------------------------------

encoded_password = quote_plus(password)

engine = create_engine(
    f"mysql+pymysql://{username}:{encoded_password}@{host}/{database}"
)

try:
    with engine.connect() as connection:
        print("Connected to MySQL successfully!")

    # --------------------------------
    # 3. READ CUSTOMER CSV FILE
    # --------------------------------

    customers = pd.read_csv(
        "data/clean_customers.csv"
    )

    print("Customer CSV file loaded successfully!")

    # --------------------------------
    # 4. SELECT REQUIRED COLUMNS
    # --------------------------------

    dim_customer = customers[
        [
            "customer_id",
            "customer_unique_id",
            "customer_zip_code_prefix",
            "customer_city",
            "customer_state"
        ]
    ].copy()

    # --------------------------------
    # 5. CLEAN CUSTOMER DATA
    # --------------------------------

    dim_customer = dim_customer.drop_duplicates(
        subset=["customer_id"]
    )

    dim_customer["customer_zip_code_prefix"] = (
        pd.to_numeric(
            dim_customer["customer_zip_code_prefix"],
            errors="coerce"
        )
    )

    dim_customer["customer_zip_code_prefix"] = (
        dim_customer["customer_zip_code_prefix"].astype("Int64")
    )

    print("Customer data cleaned successfully!")

    # --------------------------------
    # 6. LOAD DATA INTO MYSQL
    # --------------------------------

    with engine.begin() as connection:

        connection.execute(
            text("DELETE FROM dim_customer")
        )

        dim_customer.to_sql(
            name="dim_customer",
            con=connection,
            if_exists="append",
            index=False
        )

    print("Customer data loaded successfully!")

    # --------------------------------
    # 7. VERIFY LOADED RECORDS
    # --------------------------------

    with engine.connect() as connection:

        result = connection.execute(
            text("SELECT COUNT(*) FROM dim_customer")
        )

        total_records = result.scalar()

        print("Total customer records:", total_records)

    print("CUSTOMER ETL PROCESS COMPLETED!")

except Exception as error:
    print("Error occurred:", error)

finally:
    engine.dispose()
