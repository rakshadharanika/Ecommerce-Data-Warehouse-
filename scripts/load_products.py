
import pandas as pd
from sqlalchemy import create_engine, text
from urllib.parse import quote_plus
import getpass

# --------------------------------
# 1. MYSQL CONNECTION DETAILS
# --------------------------------

username = "root"
password = getpass.getpass("Enter MySQL password: ")
host = "localhost"
database = "ecommerce_dw"

# --------------------------------
# 2. CONNECT TO MYSQL
# --------------------------------

encoded_password = quote_plus(password)

engine = create_engine(
    f"mysql+pymysql://{username}:{encoded_password}@{host}/{database}"
)

try:
    with engine.connect() as connection:
        print("Connected to MySQL successfully!")

    # --------------------------------
    # 3. READ PRODUCT CSV FILE
    # --------------------------------

    products = pd.read_csv("data/clean_products.csv")

    print("Product CSV file loaded successfully!")

    # --------------------------------
    # 4. SELECT REQUIRED COLUMNS
    # --------------------------------

    dim_product = products[
        [
            "product_id",
            "product_category_name",
            "product_name_lenght",
            "product_description_lenght",
            "product_photos_qty",
            "product_weight_g",
            "product_length_cm",
            "product_height_cm",
            "product_width_cm"
        ]
    ].copy()

    # --------------------------------
    # 5. RENAME COLUMNS
    # --------------------------------

    dim_product = dim_product.rename(columns={
        "product_name_lenght": "product_name_length",
        "product_description_lenght": "product_description_length"
    })

    # --------------------------------
    # 6. CLEAN PRODUCT DATA
    # --------------------------------

    dim_product = dim_product.drop_duplicates(
        subset=["product_id"]
    )

    print("Product data cleaned successfully!")

    # --------------------------------
    # 7. LOAD DATA INTO MYSQL
    # --------------------------------

    with engine.begin() as connection:

        connection.execute(
            text("DELETE FROM dim_product")
        )

        dim_product.to_sql(
            name="dim_product",
            con=connection,
            if_exists="append",
            index=False
        )

    print("Product data loaded successfully!")

    # --------------------------------
    # 8. VERIFY RECORDS
    # --------------------------------

    with engine.connect() as connection:

        result = connection.execute(
            text("SELECT COUNT(*) FROM dim_product")
        )

        total_records = result.scalar()

        print("Total product records:", total_records)

    print("PRODUCT ETL PROCESS COMPLETED!")

except Exception as error:
    print("Error occurred:", error)

finally:
    engine.dispose()
