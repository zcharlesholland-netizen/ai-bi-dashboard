"""
utils.py
Helper functions for the Streamlit application.
"""

import pandas as pd
import sqlite3
import os
import re

DB_PATH = os.path.join(os.path.dirname(__file__), "database", "business.db")


def sql_to_dataframe(sql: str) -> pd.DataFrame | None:
    if not sql or sql == "SQL not captured":
        return None

    clean_sql = sql.strip().rstrip(";") + ";"

    if not clean_sql.upper().startswith("SELECT"):
        return None

    try:
        conn = sqlite3.connect(DB_PATH)
        df = pd.read_sql_query(clean_sql, conn)
        conn.close()
        return df
    except Exception:
        return None


def format_sql_for_display(sql: str) -> str:
    if not sql:
        return ""

    keywords = [
        "SELECT", "FROM", "WHERE", "JOIN", "LEFT JOIN", "INNER JOIN",
        "GROUP BY", "ORDER BY", "HAVING", "LIMIT", "ON", "AND", "OR",
        "AS", "SUM", "COUNT", "AVG", "MAX", "MIN", "DISTINCT"
    ]

    result = sql.strip()
    for keyword in keywords:
        result = re.sub(
            rf"\b{keyword}\b",
            keyword,
            result,
            flags=re.IGNORECASE
        )
    return result


def init_session_history(session_state) -> None:
    if "history" not in session_state:
        session_state.history = []


def add_to_history(session_state, question: str, sql: str, answer: str) -> None:
    session_state.history.append({
        "question": question,
        "sql": sql,
        "answer": answer
    })