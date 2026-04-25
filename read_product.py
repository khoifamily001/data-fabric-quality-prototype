import sqlite3
import pandas as pd

# Connect to the database
conn = sqlite3.connect("product.db")

# Read the products table
df = pd.read_sql_query("SELECT * FROM products", conn)

# Close connection
conn.close()

print(df.head())