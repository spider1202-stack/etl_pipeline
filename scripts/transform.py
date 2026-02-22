import pandas as pd

def clean_data(df):
    df = df.drop_duplicates()
    df = df.dropna()
    return df

def normalize_data(df):
    for col in df.select_dtypes(include=["object"]).columns:
        df[col] = df[col].str.lower().str.strip()
    return df

def aggregate_data(df, group_by_col, agg_col):
    agg_df = df.groupby(group_by_col)[agg_col].sum().reset_index()
    return agg_df