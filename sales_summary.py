import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import os

# ---------------------------
# Step 1: Create database & sample table (if not exists)
# ---------------------------
db_file = "sales_data.db"
conn = sqlite3.connect(db_file)
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS sales (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product TEXT,
    quantity INTEGER,
    price REAL
)
""")

# Optional: insert sample data only if table is empty
cursor.execute("SELECT COUNT(*) FROM sales")
if cursor.fetchone()[0] == 0:
    sample_data = [
        ("Apple", 10, 1.5),
        ("Banana", 5, 0.8),
        ("Apple", 7, 1.5),
        ("Orange", 12, 1.2),
        ("Banana", 10, 0.8),
        ("Orange", 4, 1.2)
    ]
    cursor.executemany("INSERT INTO sales (product, quantity, price) VALUES (?, ?, ?)", sample_data)
    conn.commit()

# ---------------------------
# Step 2: Query sales summary
# ---------------------------
query = """
SELECT 
    product, 
    SUM(quantity) AS total_qty, 
    SUM(quantity * price) AS revenue
FROM sales
GROUP BY product
"""
df = pd.read_sql_query(query, conn)

# ---------------------------
# Step 3: Display results
# ---------------------------
print("Sales Summary:")
print(df)

# ---------------------------
# Step 4: Plot bar chart
# ---------------------------
plt.figure(figsize=(6, 4))
df.plot(kind='bar', x='product', y='revenue', legend=False)
plt.ylabel("Revenue ($)")
plt.title("Revenue by Product")
plt.tight_layout()
plt.savefig("sales_chart.png")  # Save chart
plt.show()

# Close connection
conn.close()
