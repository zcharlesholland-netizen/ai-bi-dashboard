"""
create_db.py
Builds the SQLite database and creates all four tables.
Run this once before seeding.
"""

import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "business.db")

def create_database():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # TABLE 1: customers
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS customers (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            signup_date TEXT NOT NULL,
            segment TEXT NOT NULL,
            city TEXT NOT NULL,
            churn_risk_score REAL NOT NULL
        )
    """)

    # TABLE 2: products
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            price REAL NOT NULL,
            cost REAL NOT NULL
        )
    """)

    # TABLE 3: transactions
    # customer_id and product_id are foreign keys — they reference the id
    # columns in the customers and products tables respectively
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY,
            customer_id INTEGER NOT NULL REFERENCES customers(id),
            product_id INTEGER NOT NULL REFERENCES products(id),
            quantity INTEGER NOT NULL,
            revenue REAL NOT NULL,
            date TEXT NOT NULL,
            status TEXT NOT NULL
        )
    """)

    # TABLE 4: support_tickets
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS support_tickets (
            id INTEGER PRIMARY KEY,
            customer_id INTEGER NOT NULL REFERENCES customers(id),
            issue_type TEXT NOT NULL,
            resolution_time_hours REAL NOT NULL,
            date TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()
    print("Database created successfully at:", DB_PATH)

if __name__ == "__main__":
    create_database()