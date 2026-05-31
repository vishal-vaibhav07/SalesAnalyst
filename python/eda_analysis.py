"""
Sales Performance Dashboard
Exploratory Data Analysis + KPI Exports
Outputs CSV files ready for Power BI / Excel
"""

import pandas as pd
import numpy as np
import os

CLEANED_PATH = "data/cleaned/superstore_cleaned.csv"
OUTPUT_DIR   = "data/cleaned/kpi_exports"
os.makedirs(OUTPUT_DIR, exist_ok=True)


def load(path: str) -> pd.DataFrame:
    return pd.read_csv(path, parse_dates=["order_date", "ship_date"])


# ── KPI 1: Overall Summary ───────────────────────────────
def kpi_summary(df: pd.DataFrame) -> pd.DataFrame:
    return pd.DataFrame([{
        "total_orders":       df["order_id"].nunique(),
        "total_customers":    df["customer_id"].nunique(),
        "total_sales":        round(df["sales"].sum(), 2),
        "total_profit":       round(df["profit"].sum(), 2),
        "profit_margin_pct":  round(df["profit"].sum() / df["sales"].sum() * 100, 2),
        "avg_order_value":    round(df.groupby("order_id")["sales"].sum().mean(), 2),
        "avg_discount_pct":   round(df["discount"].mean() * 100, 2),
    }])


# ── KPI 2: Profit by Region ──────────────────────────────
def kpi_region(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df.groupby("region")
          .agg(
              total_sales   =("sales",    "sum"),
              total_profit  =("profit",   "sum"),
              total_orders  =("order_id", "nunique"),
              total_units   =("quantity", "sum"),
          )
          .assign(profit_margin_pct=lambda x: (x["total_profit"] / x["total_sales"] * 100).round(2))
          .round(2)
          .sort_values("total_profit", ascending=False)
          .reset_index()
    )


# ── KPI 3: Top 10 Products ───────────────────────────────
def kpi_top_products(df: pd.DataFrame, n: int = 10) -> pd.DataFrame:
    return (
        df.groupby(["product_name", "category", "sub_category"])
          .agg(total_sales=("sales", "sum"), total_profit=("profit", "sum"), units_sold=("quantity", "sum"))
          .round(2)
          .sort_values("total_sales", ascending=False)
          .head(n)
          .reset_index()
    )


# ── KPI 4: Monthly Revenue Trend ────────────────────────
def kpi_monthly_trend(df: pd.DataFrame) -> pd.DataFrame:
    monthly = (
        df.groupby(["order_year", "order_month"])
          .agg(monthly_sales=("sales", "sum"), monthly_profit=("profit", "sum"), orders=("order_id", "nunique"))
          .round(2)
          .reset_index()
          .sort_values(["order_year", "order_month"])
    )
    monthly["mom_growth_pct"] = monthly["monthly_sales"].pct_change().mul(100).round(2)
    return monthly


# ── KPI 5: Category Performance ─────────────────────────
def kpi_category(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df.groupby(["category", "sub_category"])
          .agg(
              total_sales   =("sales",    "sum"),
              total_profit  =("profit",   "sum"),
              total_units   =("quantity", "sum"),
              avg_discount  =("discount", "mean"),
          )
          .assign(
              profit_margin_pct=lambda x: (x["total_profit"] / x["total_sales"] * 100).round(2),
              avg_discount_pct =lambda x: (x["avg_discount"] * 100).round(2),
          )
          .drop(columns="avg_discount")
          .round(2)
          .sort_values(["category", "total_sales"], ascending=[True, False])
          .reset_index()
    )


# ── KPI 6: Segment Analysis ──────────────────────────────
def kpi_segment(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df.groupby("segment")
          .agg(
              unique_customers=("customer_id", "nunique"),
              total_orders    =("order_id",    "nunique"),
              total_sales     =("sales",       "sum"),
              total_profit    =("profit",      "sum"),
          )
          .assign(avg_order_value=lambda x: (x["total_sales"] / x["total_orders"]).round(2))
          .round(2)
          .sort_values("total_sales", ascending=False)
          .reset_index()
    )


# ── KPI 7: Loss-making Products ──────────────────────────
def kpi_loss_products(df: pd.DataFrame) -> pd.DataFrame:
    result = (
        df.groupby(["product_name", "category", "sub_category"])
          .agg(total_sales=("sales", "sum"), total_profit=("profit", "sum"), avg_discount=("discount", "mean"))
          .round(2)
          .query("total_profit < 0")
          .sort_values("total_profit")
          .head(10)
          .reset_index()
    )
    result["avg_discount_pct"] = (result["avg_discount"] * 100).round(2)
    return result.drop(columns="avg_discount")


# ── Run All & Export ─────────────────────────────────────
if __name__ == "__main__":
    df = load(CLEANED_PATH)
    print(f"Loaded {len(df):,} rows for analysis\n")

    exports = {
        "kpi_summary":       kpi_summary(df),
        "kpi_region":        kpi_region(df),
        "kpi_top_products":  kpi_top_products(df),
        "kpi_monthly_trend": kpi_monthly_trend(df),
        "kpi_category":      kpi_category(df),
        "kpi_segment":       kpi_segment(df),
        "kpi_loss_products": kpi_loss_products(df),
    }

    for name, frame in exports.items():
        path = os.path.join(OUTPUT_DIR, f"{name}.csv")
        frame.to_csv(path, index=False)
        print(f"Exported {name}.csv  ({len(frame)} rows)")

    print(f"\nAll KPI exports saved to: {OUTPUT_DIR}")
    print("\n── Quick Insights ──────────────────────────────────")
    print(kpi_summary(df).T.to_string(header=False))
