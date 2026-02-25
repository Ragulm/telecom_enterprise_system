import sqlite3

conn = sqlite3.connect("telecom.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS customers(
    customer_id TEXT,
    mobile TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS orders(
    order_id TEXT,
    customer_id TEXT,
    plan TEXT,
    status TEXT
)
""")

conn.commit()
conn.close()

print("Database initialized")