import streamlit as st
import uuid
from datetime import date
import pandas as pd


def gen_id():
    return str(uuid.uuid4())

def today():
    return date.today().isoformat()

def export_csv(data_dict):
    dfs = {}
    for key, items in data_dict.items():
        if items:
            df = pd.DataFrame(items.values())
            dfs[key] = df
    return dfs


def filter_dataframe_contains(df: pd.DataFrame, query: str) -> pd.DataFrame:
    """Case-insensitive substring filter across all columns.

    More efficient than row.to_string() on each row and scales better.
    """
    if not query:
        return df
    lower_query = str(query).lower()
    if df.empty:
        return df
    matches_per_column = df.apply(
        lambda col: col.astype(str).str.lower().str.contains(lower_query, na=False),
        axis=0,
    )
    return df[matches_per_column.any(axis=1)]


