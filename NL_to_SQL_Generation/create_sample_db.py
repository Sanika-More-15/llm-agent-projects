import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "shop.db")


def create_database():
    
    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # ---- Table: customers ----
    cursor.execute("""
        CREATE TABLE customers (
            customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
            first_name TEXT NOT NULL,
            last_name TEXT NOT NULL,
            city TEXT,
            signup_date TEXT
        )
    """)

    # ---- Table: products ----
    cursor.execute("""
        CREATE TABLE products (
            product_id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_name TEXT NOT NULL,
            category TEXT,
            price REAL,
            stock_quantity INTEGER
        )
    """)

    # ---- Table: orders ----
    cursor.execute("""
        CREATE TABLE orders (
            order_id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_id INTEGER,
            order_date TEXT,
            status TEXT,
            FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
        )
    """)

    # ---- Table: order_items ----
    # (links orders to products, since one order can contain multiple products)
    cursor.execute("""
        CREATE TABLE order_items (
            order_item_id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_id INTEGER,
            product_id INTEGER,
            quantity INTEGER,
            FOREIGN KEY (order_id) REFERENCES orders(order_id),
            FOREIGN KEY (product_id) REFERENCES products(product_id)
        )
    """)

    # ---- Sample data: customers ----
    customers = [
        ("Ananya", "Rao", "Pune", "2023-02-10"),
        ("Vikram", "Nair", "Mumbai", "2022-11-05"),
        ("Ishaan", "Kapoor", "Pune", "2023-06-18"),
        ("Meera", "Joshi", "Bangalore", "2024-01-22"),
        ("Farhan", "Sheikh", "Delhi", "2023-09-30"),
    ]
    cursor.executemany(
        "INSERT INTO customers (first_name, last_name, city, signup_date) VALUES (?, ?, ?, ?)",
        customers,
    )

    # ---- Sample data: products ----
    products = [
        ("Wireless Mouse", "Electronics", 799.0, 150),
        ("Mechanical Keyboard", "Electronics", 2499.0, 80),
        ("Yoga Mat", "Fitness", 999.0, 200),
        ("Water Bottle", "Fitness", 349.0, 300),
        ("Desk Lamp", "Home", 1199.0, 60),
        ("Notebook Set", "Stationery", 249.0, 500),
    ]
    cursor.executemany(
        """INSERT INTO products
           (product_name, category, price, stock_quantity)
           VALUES (?, ?, ?, ?)""",
        products,
    )

    # ---- Sample data: orders ----
    orders = [
        (1, "2024-03-01", "Delivered"),
        (2, "2024-03-05", "Delivered"),
        (1, "2024-03-10", "Shipped"),
        (3, "2024-03-12", "Pending"),
        (4, "2024-03-15", "Delivered"),
        (5, "2024-03-18", "Cancelled"),
        (2, "2024-03-20", "Delivered"),
    ]
    cursor.executemany(
        "INSERT INTO orders (customer_id, order_date, status) VALUES (?, ?, ?)",
        orders,
    )

    # ---- Sample data: order_items ----
    order_items = [
        (1, 1, 2),   # order 1: 2x Wireless Mouse
        (1, 3, 1),   # order 1: 1x Yoga Mat
        (2, 2, 1),   # order 2: 1x Mechanical Keyboard
        (3, 4, 3),   # order 3: 3x Water Bottle
        (4, 5, 1),   # order 4: 1x Desk Lamp
        (5, 6, 5),   # order 5: 5x Notebook Set
        (6, 1, 1),   # order 6: 1x Wireless Mouse
        (7, 2, 2),   # order 7: 2x Mechanical Keyboard
        (7, 6, 2),   # order 7: 2x Notebook Set
    ]
    cursor.executemany(
        """INSERT INTO order_items
           (order_id, product_id, quantity)
           VALUES (?, ?, ?)""",
        order_items,
    )

    conn.commit()
    conn.close()
    print(f"Sample database created at: {DB_PATH}")


if __name__ == "__main__":
    create_database()