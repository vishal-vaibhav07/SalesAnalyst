"""
Sales Performance Dashboard
Built with Streamlit + Plotly
Run: streamlit run streamlit_app/app.py
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import os

# ── Page Config ─────────────────────────────────────────
st.set_page_config(
    page_title="Sales Performance Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Load Data ────────────────────────────────────────────
@st.cache_data
def load_data():
    path = "data/cleaned/superstore_cleaned.csv"
    if not os.path.exists(path):
        st.error("Dataset not found. Run `python python/data_cleaning.py` first.")
        st.stop()
    df = pd.read_csv(path, parse_dates=["order_date", "ship_date"])
    return df

df = load_data()

# ── Sidebar Filters ──────────────────────────────────────
st.sidebar.image("https://img.icons8.com/color/96/combo-chart--v2.png", width=60)
st.sidebar.title("Filters")

years = sorted(df["order_year"].unique())
selected_years = st.sidebar.multiselect("Year", years, default=years)

regions = sorted(df["region"].unique())
selected_regions = st.sidebar.multiselect("Region", regions, default=regions)

categories = sorted(df["category"].unique())
selected_categories = st.sidebar.multiselect("Category", categories, default=categories)

segments = sorted(df["segment"].unique())
selected_segments = st.sidebar.multiselect("Segment", segments, default=segments)

# Apply filters
filtered = df[
    df["order_year"].isin(selected_years) &
    df["region"].isin(selected_regions) &
    df["category"].isin(selected_categories) &
    df["segment"].isin(selected_segments)
]

# ── Title ────────────────────────────────────────────────
st.title("📊 Sales Performance Dashboard")
st.caption("Superstore Sales Dataset  |  Powered by Streamlit + Plotly")
st.divider()

# ── KPI Cards ────────────────────────────────────────────
total_sales   = filtered["sales"].sum()
total_profit  = filtered["profit"].sum()
profit_margin = (total_profit / total_sales * 100) if total_sales > 0 else 0
total_orders  = filtered["order_id"].nunique()
total_units   = filtered["quantity"].sum()
avg_discount  = filtered["discount"].mean() * 100

k1, k2, k3, k4, k5 = st.columns(5)
k1.metric("💰 Total Sales",    f"${total_sales:,.0f}")
k2.metric("📈 Total Profit",   f"${total_profit:,.0f}")
k3.metric("📊 Profit Margin",  f"{profit_margin:.1f}%")
k4.metric("🛒 Total Orders",   f"{total_orders:,}")
k5.metric("🏷️ Avg Discount",   f"{avg_discount:.1f}%")

st.divider()

# ── Row 1: Region Bar + Monthly Trend ───────────────────
col1, col2 = st.columns(2)

with col1:
    st.subheader("Profit by Region")
    region_df = (
        filtered.groupby("region")
                .agg(total_sales=("sales","sum"), total_profit=("profit","sum"))
                .round(2).reset_index()
                .sort_values("total_profit", ascending=False)
    )
    fig = px.bar(
        region_df, x="region", y=["total_sales","total_profit"],
        barmode="group",
        color_discrete_map={"total_sales":"#4C78A8","total_profit":"#F58518"},
        labels={"value":"Amount ($)","variable":"Metric"},
    )
    fig.update_layout(legend_title_text="", plot_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("Monthly Revenue Trend")
    monthly = (
        filtered.groupby(["order_year","order_month"])
                .agg(monthly_sales=("sales","sum"), monthly_profit=("profit","sum"))
                .reset_index()
                .sort_values(["order_year","order_month"])
    )
    monthly["period"] = monthly["order_year"].astype(str) + "-" + monthly["order_month"].astype(str).str.zfill(2)
    fig2 = go.Figure()
    fig2.add_trace(go.Scatter(x=monthly["period"], y=monthly["monthly_sales"],
                              mode="lines+markers", name="Sales", line=dict(color="#4C78A8")))
    fig2.add_trace(go.Scatter(x=monthly["period"], y=monthly["monthly_profit"],
                              mode="lines+markers", name="Profit", line=dict(color="#F58518")))
    fig2.update_layout(xaxis_tickangle=-45, plot_bgcolor="rgba(0,0,0,0)",
                       legend=dict(orientation="h"))
    st.plotly_chart(fig2, use_container_width=True)

# ── Row 2: Category Treemap + Top Products ───────────────
col3, col4 = st.columns(2)

with col3:
    st.subheader("Category-wise Performance")
    cat_df = (
        filtered.groupby(["category","sub_category"])
                .agg(total_sales=("sales","sum"), total_profit=("profit","sum"))
                .round(2).reset_index()
    )
    fig3 = px.treemap(
        cat_df, path=["category","sub_category"],
        values="total_sales", color="total_profit",
        color_continuous_scale="RdYlGn",
        color_continuous_midpoint=0,
        hover_data={"total_profit": True},
    )
    fig3.update_layout(margin=dict(t=30, l=0, r=0, b=0))
    st.plotly_chart(fig3, use_container_width=True)

with col4:
    st.subheader("Top 10 Products by Sales")
    top_products = (
        filtered.groupby("product_name")
                .agg(total_sales=("sales","sum"), total_profit=("profit","sum"))
                .round(2).reset_index()
                .sort_values("total_sales", ascending=False)
                .head(10)
    )
    fig4 = px.bar(
        top_products.sort_values("total_sales"),
        x="total_sales", y="product_name",
        orientation="h",
        color="total_profit",
        color_continuous_scale="RdYlGn",
        labels={"total_sales":"Sales ($)","product_name":""},
    )
    fig4.update_layout(plot_bgcolor="rgba(0,0,0,0)", coloraxis_showscale=False)
    st.plotly_chart(fig4, use_container_width=True)

# ── Row 3: Segment Pie + Quarterly Trend ────────────────
col5, col6 = st.columns(2)

with col5:
    st.subheader("Sales by Customer Segment")
    seg_df = (
        filtered.groupby("segment")["sales"].sum().reset_index()
    )
    fig5 = px.pie(seg_df, names="segment", values="sales",
                  color_discrete_sequence=px.colors.qualitative.Set2,
                  hole=0.4)
    fig5.update_traces(textposition="inside", textinfo="percent+label")
    st.plotly_chart(fig5, use_container_width=True)

with col6:
    st.subheader("Quarterly Sales")
    quarterly = (
        filtered.groupby("order_quarter")
                .agg(sales=("sales","sum"), profit=("profit","sum"))
                .round(2).reset_index()
                .sort_values("order_quarter")
    )
    fig6 = px.bar(quarterly, x="order_quarter", y="sales",
                  color="profit", color_continuous_scale="RdYlGn",
                  labels={"order_quarter":"Quarter","sales":"Sales ($)"})
    fig6.update_layout(plot_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig6, use_container_width=True)

# ── Row 4: Loss-making Products Table ───────────────────
st.divider()
st.subheader("⚠️ Loss-making Products (Top 10)")
loss_df = (
    filtered.groupby(["product_name","category","sub_category"])
            .agg(total_sales=("sales","sum"), total_profit=("profit","sum"),
                 avg_discount=("discount","mean"))
            .round(2).reset_index()
            .query("total_profit < 0")
            .sort_values("total_profit")
            .head(10)
)
loss_df["avg_discount"] = (loss_df["avg_discount"] * 100).round(1).astype(str) + "%"
loss_df.columns = ["Product","Category","Sub-Category","Total Sales","Total Profit","Avg Discount"]
st.dataframe(
    loss_df.style.format({"Total Sales":"${:,.2f}","Total Profit":"${:,.2f}"})
                 .applymap(lambda v: "color:red" if isinstance(v, float) and v < 0 else "", subset=["Total Profit"]),
    use_container_width=True,
    hide_index=True,
)

# ── Footer ───────────────────────────────────────────────
st.divider()
st.caption("Sales Performance Dashboard | Superstore Dataset | Built with Streamlit + Plotly")
