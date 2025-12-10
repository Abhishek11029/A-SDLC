"""
Create SQLite DB and ingest generated CSVs.

Usage:
    python ingest_to_sqlite.py
"""
import os
import sqlite3
import pandas as pd

DB_PATH = "ecom.db"
DATA_DIR = "data"

FILES = {
    "customers": "customers.csv",
    "products": "products.csv",
    "orders": "orders.csv",
    "order_items": "order_items.csv",
    "reviews": "reviews.csv",
}


DDL = """
PRAGMA foreign_keys = ON;

DROP TABLE IF EXISTS reviews;
DROP TABLE IF EXISTS order_items;
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS products;
DROP TABLE IF EXISTS customers;

CREATE TABLE customers (
    customer_id INTEGER PRIMARY KEY,
    first_name TEXT,
    last_name TEXT,
    email TEXT,
    signup_date TEXT,
    city TEXT,
    state TEXT,
    country TEXT,
    lifetime_value REAL
);

CREATE TABLE products (
    product_id INTEGER PRIMARY KEY,
    sku TEXT,
    name TEXT,
    category TEXT,
    price REAL,
    cost REAL,
    in_stock INTEGER
);

CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY,
    order_number TEXT,
    customer_id INTEGER,
    order_date TEXT,
    status TEXT,
    shipping_cost REAL,
    total_amount REAL,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
);

CREATE TABLE order_items (
    item_id INTEGER PRIMARY KEY,
    order_id INTEGER,
    product_id INTEGER,
    quantity INTEGER,
    unit_price REAL,
    total_price REAL,
    FOREIGN KEY (order_id) REFERENCES orders(order_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
);

CREATE TABLE reviews (
    review_id INTEGER PRIMARY KEY,
    product_id INTEGER,
    customer_id INTEGER,
    rating INTEGER,
    review_date TEXT,
    review_text TEXT,
    FOREIGN KEY (product_id) REFERENCES products(product_id),
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
);
"""


def assert_files_exist():
    missing = [fname for fname in FILES.values() if not os.path.exists(os.path.join(DATA_DIR, fname))]
    if missing:
        raise SystemExit(f"Missing CSVs in data/: {missing}. Run generate_synthetic_ecom.py first.")


def load_csv(conn: sqlite3.Connection, table: str, filename: str):
    path = os.path.join(DATA_DIR, filename)
    df = pd.read_csv(path)
    df.to_sql(table, conn, if_exists="append", index=False)


def main():
    assert_files_exist()
    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)

    conn = sqlite3.connect(DB_PATH)
    with conn:
        conn.executescript(DDL)
        for table, filename in FILES.items():
            load_csv(conn, table, filename)
    conn.close()
    print(f"Ingest complete -> {DB_PATH}")


if __name__ == "__main__":
    main()

