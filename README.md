# AI Business Intelligence Dashboard

An AI-powered business intelligence dashboard that lets you ask plain English business questions and receive SQL-generated answers with data tables and Plotly visualizations.

Built with LangChain, SQLite, and Streamlit.

---

## How It Works

1. User types a plain English business question
2. A LangChain SQL Agent translates it into a SQL query
3. The query executes against a local SQLite database
4. Results are displayed as a table, a Plotly chart, and a plain English insight
5. The generated SQL is shown transparently so you can read and learn from it

---

## Architecture
```
User Question (plain English)
        ↓
LangChain SQL Agent (GPT-4o-mini)
        ↓
SQL Query generated + captured
        ↓
SQLite Database (business.db)
        ↓
Query Results (pandas DataFrame)
        ↓
Streamlit UI → Table + Plotly Chart + Insight
```

---

## Tech Stack

- Python 3.11
- LangChain + LangChain Community
- OpenAI GPT-4o-mini
- SQLite (stdlib sqlite3 + SQLAlchemy)
- Streamlit
- Plotly Express
- pandas
- Faker (database seeding)
- python-dotenv

---

## Database Schema

Four related tables seeded with realistic fake business data:

- **customers** — id, name, email, signup_date, segment, city, churn_risk_score
- **products** — id, name, category, price, cost
- **transactions** — id, customer_id, product_id, quantity, revenue, date, status
- **support_tickets** — id, customer_id, issue_type, resolution_time_hours, date

---

## Project Structure
```
ai-bi-dashboard/
├── database/
│   ├── create_db.py       # Creates the SQLite tables
│   └── seed_db.py         # Seeds 200 customers, 50 products, 1000 transactions, 500 tickets
├── data/
├── app.py                 # Streamlit UI
├── agent.py               # LangChain SQL Agent
├── charts.py              # Plotly chart generation
├── utils.py               # Helper functions
├── explore.py             # Raw SQL practice queries
├── .env                   # API keys (not committed)
└── README.md
```

---

## Setup
```bash
git clone https://github.com/zcharlesholland-netizen/ai-bi-dashboard.git
cd ai-bi-dashboard
python -m venv venv
venv\Scripts\Activate.ps1  # Windows
pip install langchain langchain-community langchain-openai openai streamlit plotly pandas faker python-dotenv sqlalchemy
```

Add your OpenAI API key to `.env`:
```
OPENAI_API_KEY=your-key-here
```

Build and seed the database:
```bash
python database/create_db.py
python database/seed_db.py
```

Run the app:
```bash
python -m streamlit run app.py
```

---

## Example Questions

1. Which product category has the highest total revenue?
2. Who are the top 5 customers by total revenue?
3. What is the total revenue by customer segment?
4. Which customers have the highest churn risk score?
5. What was the total revenue per month in 2024?
6. What is the average resolution time by support ticket issue type?
7. Which city has the most customers?
8. What is the total revenue by transaction status?
9. Which products have the highest profit margin?
10. How many support tickets were filed per month in 2024?

---

## SQL Concepts Learned Through Building

This project was built as a deliberate SQL learning exercise. Every query the agent generates is displayed transparently in the UI. The following SQL concepts were learned by reading and analyzing agent-generated queries throughout the build:

- **SELECT** — choosing which columns to return from a table
- **WHERE** — filtering rows by condition, including LIKE for pattern matching
- **ORDER BY + LIMIT** — sorting results and capping the number of rows returned
- **GROUP BY** — collapsing rows into groups for aggregation
- **Aggregate functions** — SUM(), COUNT(), AVG(), MAX(), MIN() applied across groups
- **INNER JOIN** — merging two tables on a shared key column
- **Multi-table JOIN** — joining three tables in a single query
- **Table aliases** — using shorthand names (c, t, p) for cleaner queries
- **strftime()** — extracting year and month from date columns in SQLite
- **Schema design** — why data is split across multiple tables with foreign keys
- **Normalization** — storing customer data once and referencing it by ID

SQL was learned through building rather than through a course — every concept was encountered in real context while solving a real engineering problem.