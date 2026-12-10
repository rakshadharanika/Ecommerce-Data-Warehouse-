import pandas as pd

# Dictionary containing dataset names and file paths
datasets = {
    "Customers": "../data/olist_customers_dataset.csv",
    "Orders": "../data/olist_orders_dataset.csv",
    "Order Items": "../data/olist_order_items_dataset.csv",
    "Payments": "../data/olist_order_payments_dataset.csv",
    "Products": "../data/olist_products_dataset.csv",
    "Reviews": "../data/olist_order_reviews_dataset.csv",
    "Sellers": "../data/olist_sellers_dataset.csv"
}

for name, path in datasets.items():
    print("=" * 60)
    print(name)
    print("=" * 60)

    df = pd.read_csv(path)

    print("Shape:", df.shape)
    print("Columns:")
    print(df.columns.tolist())

    print("\nFirst 5 rows:")
    print(df.head())

    print("\n")