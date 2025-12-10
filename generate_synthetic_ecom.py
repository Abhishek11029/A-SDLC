"""
Generate synthetic ecommerce CSVs with referential integrity.

Usage:
    python generate_synthetic_ecom.py
"""
import csv
import os
import random
from dataclasses import dataclass
from datetime import datetime, timedelta
from typing import Dict, List, Tuple

try:
    from faker import Faker
except Exception:
    raise SystemExit("Please install faker: pip install -r requirements.txt")

fake = Faker()
random.seed(42)
Faker.seed(42)

OUT_DIR = "data"
os.makedirs(OUT_DIR, exist_ok=True)


def random_date(start_days_ago: int, end_days_ago: int) -> str:
    """Return ISO date string between now-end and now-start."""
    start = datetime.utcnow() - timedelta(days=start_days_ago)
    end = datetime.utcnow() - timedelta(days=end_days_ago)
    return fake.date_between(start_date=start, end_date=end).isoformat()


# Customers
NUM_CUSTOMERS = 1000
customers_path = os.path.join(OUT_DIR, "customers.csv")
with open(customers_path, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(
        [
            "customer_id",
            "first_name",
            "last_name",
            "email",
            "signup_date",
            "city",
            "state",
            "country",
            "lifetime_value",
        ]
    )
    for cid in range(1, NUM_CUSTOMERS + 1):
        fn = fake.first_name()
        ln = fake.last_name()
        email = f"{fn.lower()}.{ln.lower()}{random.randint(1,999)}@{fake.free_email_domain()}"
        signup = random_date(365 * 3, 0)
        city = fake.city()
        state = fake.state()
        country = fake.country()
        ltv = round(random.uniform(50, 5000), 2)
        writer.writerow(
            [cid, fn, ln, email, signup, city, state, country, f"{ltv:.2f}"]
        )


# Products
NUM_PRODUCTS = 200
CATEGORIES = ["Electronics", "Home", "Apparel", "Toys", "Books", "Beauty"]

products_path = os.path.join(OUT_DIR, "products.csv")
product_prices: Dict[int, float] = {}

with open(products_path, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["product_id", "sku", "name", "category", "price", "cost", "in_stock"])
    for pid in range(1, NUM_PRODUCTS + 1):
        cat = random.choice(CATEGORIES)
        name = f"{fake.word().capitalize()} {cat[:-1]} {random.randint(1, 200)}"
        sku = f"SKU{pid:05d}"
        price = round(random.uniform(5, 500), 2)
        cost = round(price * random.uniform(0.4, 0.8), 2)
        in_stock = random.randint(0, 500)
        product_prices[pid] = price
        writer.writerow([pid, sku, name, cat, f"{price:.2f}", f"{cost:.2f}", in_stock])


# Orders and order items
NUM_ORDERS = 5000
STATUSES = ["completed", "cancelled", "returned", "processing"]
orders_path = os.path.join(OUT_DIR, "orders.csv")
order_items_path = os.path.join(OUT_DIR, "order_items.csv")

order_totals: Dict[int, float] = {}

with open(orders_path, "w", newline="", encoding="utf-8") as orders_file, open(
    order_items_path, "w", newline="", encoding="utf-8"
) as items_file:
    order_writer = csv.writer(orders_file)
    items_writer = csv.writer(items_file)
    order_writer.writerow(
        [
            "order_id",
            "order_number",
            "customer_id",
            "order_date",
            "status",
            "shipping_cost",
            "total_amount",
        ]
    )
    items_writer.writerow(
        ["item_id", "order_id", "product_id", "quantity", "unit_price", "total_price"]
    )

    item_id = 1
    for oid in range(1, NUM_ORDERS + 1):
        order_number = f"ORD{100000 + oid}"
        customer_id = random.randint(1, NUM_CUSTOMERS)
        order_date = random_date(365 + 180, 0)  # last 18 months
        status = random.choices(STATUSES, weights=[0.85, 0.05, 0.05, 0.05])[0]
        shipping = (
            round(random.choice([0, 9.99, 14.99, 19.99, 29.99]), 2)
            if random.random() < 0.25
            else round(random.uniform(0, 12), 2)
        )

        # Generate items for this order
        num_items = random.randint(1, 5)
        used_products = set()
        order_total_items = 0.0

        for _ in range(num_items):
            product_id = random.randint(1, NUM_PRODUCTS)
            # discourage duplicates within the same order
            while product_id in used_products and random.random() < 0.7:
                product_id = random.randint(1, NUM_PRODUCTS)
            used_products.add(product_id)

            base_price = product_prices[product_id]
            # slight price variance per order
            unit_price = round(base_price * random.uniform(0.95, 1.05), 2)
            quantity = random.choices([1, 1, 1, 2, 3, 4, 5], weights=[50, 20, 15, 7, 5, 2, 1])[0]
            total_price = round(unit_price * quantity, 2)

            items_writer.writerow(
                [item_id, oid, product_id, quantity, f"{unit_price:.2f}", f"{total_price:.2f}"]
            )
            order_total_items += total_price
            item_id += 1

        order_total = round(order_total_items + shipping, 2)
        order_totals[oid] = order_total
        order_writer.writerow(
            [
                oid,
                order_number,
                customer_id,
                order_date,
                status,
                f"{shipping:.2f}",
                f"{order_total:.2f}",
            ]
        )


# Reviews
NUM_REVIEWS = 1200
reviews_path = os.path.join(OUT_DIR, "reviews.csv")
with open(reviews_path, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(
        ["review_id", "product_id", "customer_id", "rating", "review_date", "review_text"]
    )
    for rid in range(1, NUM_REVIEWS + 1):
        product_id = random.randint(1, NUM_PRODUCTS)
        customer_id = random.randint(1, NUM_CUSTOMERS)
        rating = random.choices([5, 4, 3, 2, 1], weights=[40, 30, 15, 10, 5])[0]
        review_date = random_date(365 + 180, 0)
        review_text = fake.sentence(nb_words=random.randint(8, 20))
        writer.writerow([rid, product_id, customer_id, rating, review_date, review_text])


print("Generated CSVs in data/:")
print(f" - customers: {NUM_CUSTOMERS}")
print(f" - products: {NUM_PRODUCTS}")
print(f" - orders: {NUM_ORDERS}")
print(f" - reviews: {NUM_REVIEWS}")
print(f" - order_items: created")

