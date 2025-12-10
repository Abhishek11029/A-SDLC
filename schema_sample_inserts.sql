PRAGMA foreign_keys = ON;

-- DDL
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

-- Sample data (first 5 rows per CSV example)
INSERT INTO customers VALUES
    (1,'John','Doe','john.doe87@example.com','2023-04-12','Seattle','WA','USA',2150.45),
    (2,'Maria','Garcia','maria.garcia214@example.com','2024-02-03','Austin','TX','USA',1420.10),
    (3,'Liam','Smith','liam.smith55@example.com','2022-11-19','Chicago','IL','USA',3890.72),
    (4,'Emma','Johnson','emma.johnson301@example.com','2023-08-27','Denver','CO','USA',1765.33),
    (5,'Noah','Brown','noah.brown72@example.com','2024-05-06','Miami','FL','USA',980.66);

INSERT INTO products VALUES
    (1,'SKU00001','Nova Electronics 18','Electronics',249.99,149.50,320),
    (2,'SKU00002','Cascade Home 42','Home',119.00,64.50,210),
    (3,'SKU00003','Trail Apparel 77','Apparel',59.50,28.75,440),
    (4,'SKU00004','Orbit Toys 11','Toys',34.99,18.20,180),
    (5,'SKU00005','Atlas Books 65','Books',18.75,7.90,520);

INSERT INTO orders VALUES
    (1,'ORD100001',2,'2024-12-02','completed',4.99,124.99),
    (2,'ORD100002',1,'2024-11-15','completed',0.00,45.00),
    (3,'ORD100003',3,'2024-07-21','processing',7.99,217.99),
    (4,'ORD100004',4,'2024-03-09','completed',5.49,85.48),
    (5,'ORD100005',5,'2024-10-28','cancelled',3.99,33.99);

INSERT INTO order_items VALUES
    (1,1,2,1,120.00,120.00),
    (2,2,1,1,45.00,45.00),
    (3,3,3,2,60.00,120.00),
    (4,3,4,2,45.00,90.00),
    (5,4,5,2,39.99,79.98);

INSERT INTO reviews VALUES
    (1,1,2,5,'2024-10-12','Great build quality and fast shipping.'),
    (2,3,1,4,'2024-06-18','Fits well, fabric is comfortable.'),
    (3,2,3,3,'2024-09-02','Decent value but packaging was damaged.'),
    (4,5,4,5,'2024-11-25','Loved the story, highly recommend.'),
    (5,4,5,2,'2024-08-04','Toy broke after a week, disappointed.');

