"""
agent.py
LangChain SQL Agent setup and query execution.
"""

import os
from dotenv import load_dotenv
from langchain_community.utilities import SQLDatabase
from langchain_community.agent_toolkits import create_sql_agent
from langchain_openai import ChatOpenAI
from langchain_core.callbacks.base import BaseCallbackHandler

load_dotenv()

DB_PATH = os.path.join(os.path.dirname(__file__), "database", "business.db")

SYSTEM_PROMPT = """You are a business intelligence SQL assistant.
You have access to a SQLite database with four tables:
- customers (id, name, email, signup_date, segment, city, churn_risk_score)
- products (id, name, category, price, cost)
- transactions (id, customer_id, product_id, quantity, revenue, date, status)
- support_tickets (id, customer_id, issue_type, resolution_time_hours, date)

RULES YOU MUST FOLLOW:
1. Only write SELECT queries. Never write INSERT, UPDATE, DELETE, or DROP.
2. Always use table aliases (c for customers, p for products, t for transactions, s for support_tickets).
3. Always LIMIT results to 100 rows unless the user specifically asks for all data.
4. For date comparisons use strftime('%Y-%m-%d', date) format.
5. When joining tables always specify the ON condition explicitly.
6. Before writing SQL, briefly explain in one sentence what you are going to do.
7. After getting results, give a clear plain English summary of the business insight.
"""


class SQLCaptureHandler(BaseCallbackHandler):
    def __init__(self):
        self.captured_sql = None

    def on_agent_action(self, action, **kwargs):
        if hasattr(action, "tool_input"):
            tool_input = action.tool_input
            if isinstance(tool_input, str):
                self.captured_sql = tool_input
            elif isinstance(tool_input, dict):
                self.captured_sql = tool_input.get("query", str(tool_input))


def build_agent():
    db = SQLDatabase.from_uri(
        f"sqlite:///{DB_PATH}",
        include_tables=["customers", "products", "transactions", "support_tickets"]
    )

    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0,
        openai_api_key=os.getenv("OPENAI_API_KEY")
    )

    agent = create_sql_agent(
        llm=llm,
        db=db,
        agent_type="openai-tools",
        verbose=True,
        system_message=SYSTEM_PROMPT,
        max_iterations=10,
        max_execution_time=30,
    )

    return agent


def run_query(question: str) -> dict:
    handler = SQLCaptureHandler()

    try:
        agent = build_agent()

        result = agent.invoke(
            {"input": question},
            config={"callbacks": [handler]}
        )

        return {
            "sql": handler.captured_sql or "SQL not captured",
            "answer": result.get("output", "No answer returned"),
            "error": None
        }

    except Exception as e:
        return {
            "sql": handler.captured_sql or "SQL not captured",
            "answer": None,
            "error": str(e)
        }


if __name__ == "__main__":
    test_questions = [
        "Which product category has the highest total revenue?",
        "How many customers are in each segment?",
        "Who are the top 5 customers by total revenue?"
    ]

    for question in test_questions:
        print(f"\n{'='*60}")
        print(f"QUESTION: {question}")
        print("="*60)
        result = run_query(question)
        print(f"\nSQL GENERATED:\n{result['sql']}")
        print(f"\nANSWER:\n{result['answer']}")
        if result['error']:
            print(f"\nERROR:\n{result['error']}")
