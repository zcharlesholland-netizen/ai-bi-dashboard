"""
seed_db.py
Populates the database with realistic fake business data.
Run this once after create_db.py.
"""

import sqlite3
import os
import random
from faker import Faker
from datetime import datetime, timedelta

fake = Faker()
DB_PATH = os.path.join(os.path.dirname(__file__), "business.db")

NUM_CUSTOMERS = 200
NUM_PRODUCTS = 50
NUM_TRANSACTIONS = 1000
NUM_TICKETS = 500

SEGMENTS = ["Enterprise", "SMB", "Startup", "Consumer"]
CITIES = ["Atlanta", "Charlotte", "Miami", "New York", "Chicago",
          "Dallas", "Austin", "Seattle", "Denver", "Boston"]
STATUSES = ["completed", "refunded", "pending"]
ISSUE_TYPES = ["billing", "technical", "shipping", "account", "other"]

PRODUCT_DATA = {
    "Software": ["CRM Pro", "Analytics Suite", "Cloud Backup", "Security Shield",
                 "DevOps Toolkit", "Data Pipeline", "AI Assistant", "Reporting Engine",
                 "Workflow Manager", "API Gateway"],
    "Hardware": ["Server Rack", "Network Switch", "Wireless Router", "SSD Drive",
                 "Workstation", "Laptop Pro", "Monitor 4K", "USB Hub", "Webcam HD", "Docking Station"],
    "Consulting": ["Strategy Session", "Architecture Review", "Security Audit",
                   "Performance Audit", "Migration Planning", "Team Training Block",
                   "Roadmap Workshop", "Code Review", "Data Assessment", "Cloud Readiness"],
    "Support": ["Basic Support Plan", "Priority Support Plan", "24/7 Support Plan",
                "Onboarding Package", "Dedicated Account Manager", "SLA Gold",
                "SLA Platinum", "Remote Support Hour", "On-site Visit", "Incident Response"],
    "Training": ["Python Bootcamp", "SQL Fundamentals", "Cloud Certification Prep",
                 "Leadership Workshop", "Agile Certification", "Data Literacy Course",
                 "Security Awareness", "DevOps Foundations", "AI Essentials", "Excel Mastery"]
}

def random_date(start_year=2022, end_year=2025):
    start = datetime(start_year, 1, 1)
    end = datetime(end_year, 12, 31)
    delta = end - start
    random_days = random.randint(0, delta.days)
    return (start + timedelta(days=random_days)).strftime("%Y-%m-%d")

def seed_customers(cursor):
    print("Seeding customers...")
    customers = []
    for _ in range(NUM_CUSTOMERS):
        customers.append((
            fake.name(),
            fake.email(),
            random_date(2022, 2024),
            random.choice(SEGMENTS),
            random.choice(CITIES),
            round(random.uniform(0.0, 1.0), 2)
        ))
    sql = "INSERT INTO customers (name, email, signup_date, segment, city, churn_risk_score) VALUES (?, ?, ?, ?, ?, ?)"
    cursor.executemany(sql, customers)
    print(f"  {NUM_CUSTOMERS} customers inserted.")

def seed_products(cursor):
    print("Seeding products...")
    products = []
    for category, names in PRODUCT_DATA.items():
        for name in names:
            price = round(random.uniform(49.0, 2999.0), 2)
            cost = round(price * random.uniform(0.3, 0.7), 2)
            products.append((name, category, price, cost))
    sql = "INSERT INTO products (name, category, price, cost) VALUES (?, ?, ?, ?)"
    cursor.executemany(sql, products)
    print(f"  {len(products)} products inserted.")

def seed_transactions(cursor):
    print("Seeding transactions...")
    customer_ids = [row[0] for row in cursor.execute("SELECT id FROM customers").fetchall()]
    product_ids = [row[0] for row in cursor.execute("SELECT id FROM products").fetchall()]
    transactions = []
    for _ in range(NUM_TRANSACTIONS):
        product_id = random.choice(product_ids)
        quantity = random.randint(1, 10)
        price = cursor.execute("SELECT price FROM products WHERE id = ?", (product_id,)).fetchone()[0]
        revenue = round(price * quantity, 2)
        transactions.append((
            random.choice(customer_ids),
            product_id,
            quantity,
            revenue,
            random_date(2023, 2025),
            random.choice(STATUSES)
        ))
    sql = "INSERT INTO transactions (customer_id, product_id, quantity, revenue, date, status) VALUES (?, ?, ?, ?, ?, ?)"
    cursor.executemany(sql, transactions)
    print(f"  {NUM_TRANSACTIONS} transactions inserted.")

def seed_support_tickets(cursor):
    print("Seeding support tickets...")
    customer_ids = [row[0] for row in cursor.execute("SELECT id FROM customers").fetchall()]
    tickets = []
    for _ in range(NUM_TICKETS):
        tickets.append((
            random.choice(customer_ids),
            random.choice(ISSUE_TYPES),
            round(random.uniform(0.5, 72.0), 1),
            random_date(2023, 2025)
        ))
    sql = "INSERT INTO support_tickets (customer_id, issue_type, resolution_time_hours, date) VALUES (?, ?, ?, ?)"
    cursor.executemany(sql, tickets)
    print(f"  {NUM_TICKETS} tickets inserted.")

def seed_database():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    seed_customers(cursor)
    seed_products(cursor)
    seed_transactions(cursor)
    seed_support_tickets(cursor)
    conn.commit()
    conn.close()
    print("\nAll done. Database is seeded and ready.")

if __name__ == "__main__":
    seed_database()