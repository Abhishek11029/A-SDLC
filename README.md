ecom-synth
==========

Synthetic e-commerce dataset generator, SQLite ingestion, and reusable SQL queries. Generates five CSVs with referential integrity, loads them into `ecom.db`, and includes an example analytics query.

Requirements
------------
- Python 3.10+
- `pip install -r requirements.txt`
- SQLite3 CLI (optional for manual inspection)

Quickstart
----------
```bash
# 1) (optional) create a virtualenv
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate

# 2) install deps
pip install -r requirements.txt

# 3) generate CSVs
python generate_synthetic_ecom.py

# 4) ingest into sqlite
python ingest_to_sqlite.py

# 5) run the analytics query
sqlite3 ecom.db -header -csv -init queries.sql "" | head
```

Files
-----
- `generate_synthetic_ecom.py` – builds five CSVs in `data/` with realistic ecommerce relationships.
- `ingest_to_sqlite.py` – creates `ecom.db` with typed tables + foreign keys, and loads all CSVs.
- `queries.sql` – top-10 customers by revenue in last 365 days (completed orders).
- `schema_sample_inserts.sql` – SQLite DDL plus sample INSERTs for the first 5 rows of each CSV.
- `data/` – generated CSVs: customers, products, orders, order_items, reviews.

GitHub push (after creating a repo)
-----------------------------------
```bash
git init
git add .
git commit -m "Initial commit: synthetic ecom generator + sqlite ingestion"
git branch -M main
git remote add origin <GITHUB-URL>
git push -u origin main
```

Notes
-----
- Randomness is seeded for reproducibility.
- Monetary values are formatted to two decimals; dates are ISO `YYYY-MM-DD`.
- Orders are generated across the last 18 months; customers across the last 3 years.

