"""
app.py
Main Streamlit application for the AI Business Intelligence Dashboard.
"""

import streamlit as st
from agent import run_query
from charts import generate_chart
from utils import sql_to_dataframe, format_sql_for_display, init_session_history, add_to_history

st.set_page_config(
    page_title="AI Business Intelligence Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 AI Business Intelligence Dashboard")
st.markdown("Ask any business question in plain English and get SQL-powered answers with charts.")

init_session_history(st.session_state)

with st.sidebar:
    st.header("🕓 Query History")
    if not st.session_state.history:
        st.caption("Your previous questions will appear here.")
    else:
        for i, item in enumerate(reversed(st.session_state.history)):
            with st.expander(f"Q: {item['question'][:40]}..."):
                st.code(item["sql"], language="sql")
                st.caption(item["answer"][:200] if item["answer"] else "")

st.divider()

question = st.text_input(
    "Ask a business question:",
    placeholder="e.g. Which product category has the highest total revenue?",
    key="question_input"
)

run_button = st.button("Run Query", type="primary", use_container_width=True)

if run_button and question.strip():
    with st.spinner("Thinking..."):
        result = run_query(question)

    if result["error"]:
        st.error("Something went wrong. Try rephrasing your question.")
        with st.expander("Error details"):
            st.code(result["error"])
        if result["sql"] and result["sql"] != "SQL not captured":
            st.subheader("Attempted SQL")
            st.code(result["sql"], language="sql")

    else:
        add_to_history(st.session_state, question, result["sql"], result["answer"])

        st.divider()

        col1, col2, col3 = st.columns([1.2, 1.5, 1.3])

        with col1:
            st.subheader("🔍 Generated SQL")
            st.code(format_sql_for_display(result["sql"]), language="sql")

        with col2:
            st.subheader("📋 Query Results")
            df = sql_to_dataframe(result["sql"])
            if df is not None and not df.empty:
                st.dataframe(df, use_container_width=True)
                st.caption(f"{len(df)} rows returned")
            else:
                st.info("No data returned for this query.")

        with col3:
            st.subheader("💡 Insight")
            st.markdown(result["answer"])

        st.divider()
        st.subheader("📈 Visualization")
        if df is not None and not df.empty:
            fig = generate_chart(df)
            if fig:
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("No chart could be generated for this result shape.")
        else:
            st.info("No data available to chart.")

elif run_button and not question.strip():
    st.warning("Please enter a question before running.")