import pandas as pd

# Read all datasets
customers = pd.read_csv("../data/olist_customers_dataset.csv")
orders = pd.read_csv("../data/olist_orders_dataset.csv")
order_items = pd.read_csv("../data/olist_order_items_dataset.csv")
payments = pd.read_csv("../data/olist_order_payments_dataset.csv")
products = pd.read_csv("../data/olist_products_dataset.csv")
reviews = pd.read_csv("../data/olist_order_reviews_dataset.csv")
sellers = pd.read_csv("../data/olist_sellers_dataset.csv")

# Store all datasets in a dictionary
datasets = {
    "Customers": customers,
    "Orders": orders,
    "Order Items": order_items,
    "Payments": payments,
    "Products": products,
    "Reviews": reviews,
    "Sellers": sellers
}

# Check every dataset
for name, df in datasets.items():

    print("=" * 60)
    print(name)
    print("=" * 60)

    print("\nShape:")
    print(df.shape)

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Rows:")
    print(df.duplicated().sum())

    print("\nData Types:")
    print(df.dtypes)

    print("\nCleaning Data...")

    # Remove duplicate rows
    df = df.drop_duplicates()

    # Fill missing values
    for column in df.columns:
        if df[column].dtype == "object":
            df[column] = df[column].fillna("Unknown")
        else:
            df[column] = df[column].fillna(0)

    # Convert date columns to datetime
    for column in df.columns:
        if "timestamp" in column or "date" in column:
            df[column] = pd.to_datetime(df[column], errors="coerce")

    print("Cleaning Completed!")

    # Save cleaned dataset
    file_name = name.lower().replace(" ", "_")
    df.to_csv(f"../data/clean_{file_name}.csv", index=False)

print("=" * 60)
print("All datasets cleaned successfully!")
print("Cleaned files are saved inside the data folder.")