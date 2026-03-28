"""
explore.py
Raw SQL practice against the business database.
Run this file to see query results directly in the terminal.
"""

import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "database", "business.db")

def run_query(label, sql):
    """Run a SQL query and print the results cleanly."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(sql)
    rows = cursor.fetchall()
    headers = [description[0] for description in cursor.description]
    conn.close()

    print(f"\n{'='*60}")
    print(f"QUERY: {label}")
    print(f"SQL: {sql.strip()}")
    print(f"{'-'*60}")
    print("  |  ".join(headers))
    print("-" * 60)
    for row in rows:
        print("  |  ".join(str(val) for val in row))
    print(f"({len(rows)} rows returned)")

# ----------------------------------------
# QUERY 1 — Basic SELECT
# Plain English: "Show me the first 5 customers"
# ----------------------------------------
run_query(
    "First 5 customers",
    "SELECT id, name, city, segment FROM customers LIMIT 5"
)

# ----------------------------------------
# QUERY 2 — WHERE filter
# Plain English: "Show me only Enterprise customers"
# ----------------------------------------
run_query(
    "Enterprise customers only",
    "SELECT name, city, segment FROM customers WHERE segment = 'Enterprise' LIMIT 5"
)

# ----------------------------------------
# QUERY 3 — ORDER BY
# Plain English: "Which customers have the highest churn risk?"
# ----------------------------------------
run_query(
    "Highest churn risk customers",
    "SELECT name, city, churn_risk_score FROM customers ORDER BY churn_risk_score DESC LIMIT 5"
)

# ----------------------------------------
# QUERY 4 — COUNT aggregate
# Plain English: "How many customers are in each segment?"
# ----------------------------------------
run_query(
    "Customer count by segment",
    "SELECT segment, COUNT(*) as customer_count FROM customers GROUP BY segment ORDER BY customer_count DESC"
)

# ----------------------------------------
# QUERY 5 — SUM aggregate
# Plain English: "What is the total revenue across all transactions?"
# ----------------------------------------
run_query(
    "Total revenue",
    "SELECT SUM(revenue) as total_revenue FROM transactions"
)

# ----------------------------------------
# QUERY 6 — GROUP BY with SUM
# Plain English: "What is total revenue by transaction status?"
# ----------------------------------------
run_query(
    "Revenue by status",
    "SELECT status, SUM(revenue) as total_revenue, COUNT(*) as num_transactions FROM transactions GROUP BY status"
)

# ----------------------------------------
# QUERY 7 — INNER JOIN across two tables
# Plain English: "Show me transactions with the customer name attached"
# New concept: JOIN merges two tables on a shared key
# ----------------------------------------
run_query(
    "Transactions with customer names (JOIN)",
    """SELECT c.name, t.revenue, t.date, t.status
       FROM transactions t
       JOIN customers c ON t.customer_id = c.id
       ORDER BY t.revenue DESC
       LIMIT 5"""
)

# ----------------------------------------
# QUERY 8 — Three table JOIN
# Plain English: "Show me what each customer bought and from which category"
# ----------------------------------------
run_query(
    "Customer purchases with product category (3-table JOIN)",
    """SELECT c.name, p.name as product, p.category, t.revenue
       FROM transactions t
       JOIN customers c ON t.customer_id = c.id
       JOIN products p ON t.product_id = p.id
       ORDER BY t.revenue DESC
       LIMIT 5"""
)

# ----------------------------------------
# QUERY 9 — GROUP BY with JOIN
# Plain English: "Which product category makes the most revenue?"
# This is the full query from your SQL foundations lesson
# ----------------------------------------
run_query(
    "Total revenue by product category",
    """SELECT p.category, SUM(t.revenue) as total_revenue, COUNT(*) as num_sales
       FROM transactions t
       JOIN products p ON t.product_id = p.id
       GROUP BY p.category
       ORDER BY total_revenue DESC"""
)

# ----------------------------------------
# QUERY 10 — Date filtering with strftime
# Plain English: "What was total revenue in 2024?"
# strftime is SQLite's date formatting function
# ----------------------------------------
run_query(
    "Total revenue in 2024",
    """SELECT strftime('%Y', date) as year, SUM(revenue) as total_revenue
       FROM transactions
       GROUP BY year
       ORDER BY year"""
)