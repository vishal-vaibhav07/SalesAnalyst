"""
Sales Performance Dashboard
Data Cleaning Script
Dataset: Superstore Sales (Kaggle)
"""

import pandas as pd
import numpy as np
import os

# ── Config ──────────────────────────────────────────────
RAW_PATH     = "data/raw/superstore.csv"
CLEANED_PATH = "data/cleaned/superstore_cleaned.csv"

os.makedirs("data/cleaned", exist_ok=True)


def load_data(path: str) -> pd.DataFrame:
    df = pd.read_csv(path, encoding="latin-1")
    print(f"Loaded {len(df):,} rows, {df.shape[1]} columns")
    return df


def clean_data(df: pd.DataFrame) -> pd.DataFrame:

    # 1. Standardize column names
    df.columns = (
        df.columns.str.strip()
                  .str.lower()
                  .str.replace(" ", "_")
                  .str.replace("-", "_")
    )

    # 2. Parse dates
    df["order_date"] = pd.to_datetime(df["order_date"], dayfirst=False)
    df["ship_date"]  = pd.to_datetime(df["ship_date"],  dayfirst=False)

    # 3. Drop duplicates
    before = len(df)
    df.drop_duplicates(subset=["order_id", "product_id"], inplace=True)
    print(f"Removed {before - len(df)} duplicate rows")

    # 4. Handle nulls
    df.dropna(subset=["sales", "profit", "order_date"], inplace=True)
    df["postal_code"].fillna("00000", inplace=True)

    # 5. Fix data types
    df["sales"]    = pd.to_numeric(df["sales"],    errors="coerce").abs()
    df["profit"]   = pd.to_numeric(df["profit"],   errors="coerce")
    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce").astype(int)
    df["discount"] = pd.to_numeric(df["discount"], errors="coerce").clip(0, 1)

    # 6. Derived columns
    df["order_year"]    = df["order_date"].dt.year
    df["order_month"]   = df["order_date"].dt.month
    df["order_quarter"] = df["order_date"].dt.to_period("Q").astype(str)
    df["month_name"]    = df["order_date"].dt.strftime("%b")
    df["profit_margin"] = np.where(df["sales"] > 0, df["profit"] / df["sales"], 0)
    df["profit_margin"] = df["profit_margin"].round(4)
    df["shipping_days"] = (df["ship_date"] - df["order_date"]).dt.days

    # 7. Standardize text fields
    for col in ["region", "category", "sub_category", "segment", "ship_mode"]:
        if col in df.columns:
            df[col] = df[col].str.strip().str.title()

    print(f"Clean dataset: {len(df):,} rows")
    return df


def print_summary(df: pd.DataFrame):
    print("\n── Summary ─────────────────────────────")
    print(f"Date range : {df['order_date'].min().date()} → {df['order_date'].max().date()}")
    print(f"Total Sales: ${df['sales'].sum():,.2f}")
    print(f"Total Profit: ${df['profit'].sum():,.2f}")
    print(f"Profit Margin: {df['profit'].sum()/df['sales'].sum()*100:.2f}%")
    print(f"\nSales by Region:\n{df.groupby('region')['sales'].sum().sort_values(ascending=False).round(2)}")
    print(f"\nSales by Category:\n{df.groupby('category')['sales'].sum().sort_values(ascending=False).round(2)}")


if __name__ == "__main__":
    df = load_data(RAW_PATH)
    df = clean_data(df)
    print_summary(df)
    df.to_csv(CLEANED_PATH, index=False)
    print(f"\nSaved cleaned data → {CLEANED_PATH}")
