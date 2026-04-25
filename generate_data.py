import pandas as pd
import numpy as np
import sqlite3
import json
from faker import Faker
import random

fake = Faker()
np.random.seed(42)

# Generate Customers

n_customers = 500

customers = pd.DataFrame({
    "customer_id": range(1, n_customers + 1),
    "age": np.random.randint(18, 81, n_customers),
    "country": np.random.choice(["DE", "FR", "IT", "ES"], n_customers),
    "signup_date": pd.to_datetime(
        np.random.choice(
            pd.date_range("2020-01-01", "2022-12-31"),
            n_customers
        )
    )
})

# Inject 30 missing ages
missing_age_indices = np.random.choice(customers.index, 30, replace=False)
customers.loc[missing_age_indices, "age"] = np.nan

customers.to_csv("customers.csv", index=False)


# Generate Products (SQLite)

n_products = 100

products = pd.DataFrame({
    "product_id": range(1, n_products + 1),
    "category": np.random.choice(
        ["Electronics", "Clothing", "Food", "Home"],
        n_products
    ),
    "base_price": np.random.uniform(5, 500, n_products)
})

# Inject 5 extreme base prices
extreme_indices = np.random.choice(products.index, 5, replace=False)
products.loc[extreme_indices, "base_price"] = np.random.uniform(2000, 5000, 5)

conn = sqlite3.connect("product.db")
products.to_sql("products", conn, if_exists="replace", index=False)
conn.close()


# Generate Transactions

n_transactions = 5000

transactions = pd.DataFrame({
    "transaction_id": range(1, n_transactions + 1),
    "customer_id": np.random.randint(1, n_customers + 1, n_transactions),
    "product_id": np.random.randint(1, n_products + 1, n_transactions),
    "price": np.random.uniform(5, 500, n_transactions),
    "quantity": np.random.randint(1, 5, n_transactions),
    "date": pd.to_datetime(
        np.random.choice(
            pd.date_range("2023-01-01", "2023-06-30"),
            n_transactions
        )
    )
})

# Inject 20 extreme prices
extreme_price_indices = np.random.choice(transactions.index, 20, replace=False)
transactions.loc[extreme_price_indices, "price"] = np.random.uniform(2000, 10000, 20)

# Inject 20 negative quantities
negative_quantity_indices = np.random.choice(transactions.index, 20, replace=False)
transactions.loc[negative_quantity_indices, "quantity"] = -np.random.randint(1, 5, 20)

# Inject 50 missing prices
missing_price_indices = np.random.choice(transactions.index, 50, replace=False)
transactions.loc[missing_price_indices, "price"] = np.nan

transactions.to_json("transactions.json", orient="records", indent=2)

print("✅ Data generation completed successfully!")