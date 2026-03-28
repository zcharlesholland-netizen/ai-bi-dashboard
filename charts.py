"""
charts.py
Plotly chart generation. Inspects the query result dataframe
and automatically selects the most appropriate chart type.
"""

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go


def is_date_column(series: pd.Series) -> bool:
    try:
        pd.to_datetime(series)
        return True
    except Exception:
        return False


def get_numeric_columns(df: pd.DataFrame) -> list:
    return df.select_dtypes(include="number").columns.tolist()


def get_string_columns(df: pd.DataFrame) -> list:
    return df.select_dtypes(include="object").columns.tolist()


def generate_chart(df: pd.DataFrame) -> go.Figure | None:
    if df is None or df.empty:
        return None

    numeric_cols = get_numeric_columns(df)
    string_cols = get_string_columns(df)

    if len(df) == 1 and len(numeric_cols) == 1:
        value = df[numeric_cols[0]].iloc[0]
        label = numeric_cols[0].replace("_", " ").title()
        fig = go.Figure(go.Indicator(
            mode="number",
            value=value,
            title={"text": label, "font": {"size": 24}},
            number={"font": {"size": 48}}
        ))
        fig.update_layout(height=250)
        return fig

    date_cols = [c for c in df.columns if is_date_column(df[c]) and c not in numeric_cols]
    if date_cols and numeric_cols:
        x_col = date_cols[0]
        y_col = numeric_cols[0]
        df_sorted = df.sort_values(x_col)
        fig = px.line(
            df_sorted,
            x=x_col,
            y=y_col,
            title=f"{y_col.replace('_', ' ').title()} Over Time",
            markers=True
        )
        fig.update_layout(height=400)
        return fig

    if len(string_cols) >= 1 and len(numeric_cols) >= 1:
        x_col = numeric_cols[0]
        y_col = string_cols[0]
        df_sorted = df.sort_values(x_col, ascending=True).tail(20)
        fig = px.bar(
            df_sorted,
            x=x_col,
            y=y_col,
            orientation="h",
            title=f"{x_col.replace('_', ' ').title()} by {y_col.replace('_', ' ').title()}",
            color=x_col,
            color_continuous_scale="blues"
        )
        fig.update_layout(height=400, showlegend=False)
        return fig

    if len(numeric_cols) >= 2:
        fig = px.bar(
            df,
            x=df.columns[0],
            y=numeric_cols,
            title="Comparison",
            barmode="group"
        )
        fig.update_layout(height=400)
        return fig

    return None