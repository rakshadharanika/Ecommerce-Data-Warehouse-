import pandas as pd

customers = pd.read_csv("../data/olist_customers_dataset.csv")

print(customers.head())

print("\nShape:")
print(customers.shape)

print("\nColumns:")
print(customers.columns)

print("\nInformation:")
print(customers.info())