import pandas as pd

customers = pd.read_csv("../data/olist_customers_dataset.csv")
orders = pd.read_csv("../data/olist_orders_dataset.csv")
order_items = pd.read_csv("../data/olist_order_items_dataset.csv")
products = pd.read_csv("../data/olist_products_dataset.csv")
payments = pd.read_csv("../data/olist_order_payments_dataset.csv")

print("Customers")
print(customers.columns)

print("\nOrders")
print(orders.columns)

print("\nOrder Items")
print(order_items.columns)

print("\nProducts")
print(products.columns)

print("\nPayments")
print(payments.columns)