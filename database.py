
import sqlite3

conn = sqlite3.connect("database/reconciliation.db")
cursor = conn.cursor()

# 1. Create merchants table
cursor.execute("""
CREATE TABLE IF NOT EXISTS merchants (
    merchant_id INTEGER PRIMARY KEY,
    merchant_name TEXT NOT NULL,
    email TEXT
)
""")

print("Merchants table created successfully!")

# 2. Insert merchant records
cursor.execute("""
INSERT OR IGNORE INTO merchants (merchant_id, merchant_name, email)
VALUES
    (1, 'Amazon', 'amazon@gmail.com'),
    (2, 'Flipkart', 'flipkart@gmail.com'),
    (3, 'Myntra', 'myntra@gmail.com')
""")

print("Merchants inserted successfully!")

# 3. Create uploads table
cursor.execute("""
CREATE TABLE IF NOT EXISTS uploads (
    upload_id INTEGER PRIMARY KEY,
    file_name TEXT NOT NULL,
    file_hash TEXT UNIQUE NOT NULL,
    source TEXT NOT NULL,
    uploaded_at TEXT NOT NULL
)
""")

print("Uploads table created successfully!")

# 4. Display merchants
cursor.execute("SELECT * FROM merchants")
rows = cursor.fetchall()

for row in rows:
    print(row)

cursor.execute("""
CREATE TABLE IF NOT EXISTS transactions (
    record_id INTEGER PRIMARY KEY,
    transaction_id TEXT NOT NULL,
    merchant_id INTEGER NOT NULL,
    amount REAL NOT NULL,
    transaction_date TEXT NOT NULL,
    source TEXT NOT NULL,
    upload_id INTEGER NOT NULL,
    FOREIGN KEY (merchant_id) REFERENCES merchants(merchant_id),
    FOREIGN KEY (upload_id) REFERENCES uploads(upload_id)
)
""")

print("Transactions table created successfully!")

cursor.execute("""
CREATE TABLE IF NOT EXISTS reconciliation_results (
    result_id INTEGER PRIMARY KEY,
    transaction_id TEXT NOT NULL,
    merchant_id INTEGER NOT NULL,
    gateway_amount REAL,
    bank_amount REAL,
    status TEXT NOT NULL,
    discrepancy_reason TEXT,
    reconciled_at TEXT NOT NULL,
    FOREIGN KEY (merchant_id) REFERENCES merchants(merchant_id)
)
""")

print("Reconciliation results table created successfully!")
# 5. Commit and close
conn.commit()
conn.close()

print("Database operations completed!")
