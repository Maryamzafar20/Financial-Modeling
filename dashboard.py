"""
Healthcare Financial Model — Interactive Dashboard
Run: streamlit run dashboard.py
"""
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

BASE = Path(__file__).resolve().parent
PROCESSED = BASE / "data" / "processed"
FIGURES = BASE / "outputs" / "figures"

st.set_page_config(page_title="Healthcare Financial Model", page_icon="📊", layout="wide")
st.title("Financial Modeling — Healthcare Case Study")
st.caption("Multi-specialty facility: cost structures, revenue performance, KPIs, and scenario modeling")

if not (PROCESSED / "monthly_summary.csv").exists():
    st.warning("Run `python scripts/run_analysis.py` first to generate data and figures.")
    st.stop()

merged = pd.read_csv(PROCESSED / "monthly_summary.csv", parse_dates=["month"])
revenue_clean = pd.read_csv(PROCESSED / "revenue_clean.csv", parse_dates=["month"])
costs_clean = pd.read_csv(PROCESSED / "costs_clean.csv", parse_dates=["month"])

y1 = merged[merged["month"].dt.year == 2022]
y2 = merged[merged["month"].dt.year == 2023]
base_rev = merged["revenue"].sum()
base_cost = merged["cost"].sum()
base_margin = (base_rev - base_cost) / base_rev * 100
yoy_rev = (y2["revenue"].sum() - y1["revenue"].sum()) / y1["revenue"].sum() * 100
yoy_cost = (y2["cost"].sum() - y1["cost"].sum()) / y1["cost"].sum() * 100
avg_rev_visit = merged["revenue_per_visit"].mean()

col1, col2, col3, col4, col5 = st.columns(5)
col1.metric("Revenue (24mo)", f"{base_rev/1e6:.2f}M")
col2.metric("Operating Margin", f"{base_margin:.1f}%")
col3.metric("YoY Revenue Growth", f"{yoy_rev:.1f}%")
col4.metric("YoY Cost Growth", f"{yoy_cost:.1f}%")
col5.metric("Avg Revenue/Visit", f"{avg_rev_visit:.0f}")

st.divider()

with st.sidebar:
    st.header("Filters")
    year_filter = st.multiselect("Year", [2022, 2023], default=[2022, 2023])
    dept_filter = st.multiselect("Department", revenue_clean["department"].unique().tolist(), default=revenue_clean["department"].unique().tolist())

merged_filtered = merged[merged["month"].dt.year.isin(year_filter)]
revenue_filtered = revenue_clean[revenue_clean["department"].isin(dept_filter)]

tab1, tab2, tab3 = st.tabs(["Charts", "Interactive Trend", "Data"])

with tab1:
    if (FIGURES / "revenue_cost_trend.png").exists():
        st.subheader("Revenue vs Cost Trend")
        st.image(str(FIGURES / "revenue_cost_trend.png"), use_container_width=True)
    if (FIGURES / "cost_structure.png").exists():
        st.subheader("Cost Structure Breakdown")
        st.image(str(FIGURES / "cost_structure.png"), use_container_width=True)
    c1, c2 = st.columns(2)
    with c1:
        if (FIGURES / "department_revenue.png").exists():
            st.subheader("Revenue by Department")
            st.image(str(FIGURES / "department_revenue.png"), use_container_width=True)
    with c2:
        if (FIGURES / "kpi_dashboard.png").exists():
            st.subheader("Key Performance Indicators")
            st.image(str(FIGURES / "kpi_dashboard.png"), use_container_width=True)
    if (FIGURES / "scenario_analysis.png").exists():
        st.subheader("Scenario Analysis")
        st.image(str(FIGURES / "scenario_analysis.png"), use_container_width=True)
    if (FIGURES / "yoy_growth.png").exists():
        st.subheader("Year-over-Year Growth")
        st.image(str(FIGURES / "yoy_growth.png"), use_container_width=True)

with tab2:
    st.subheader("Revenue vs Cost Over Time")
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=merged_filtered["month"], y=merged_filtered["revenue"]/1000, name="Revenue", mode="lines+markers"))
    fig.add_trace(go.Scatter(x=merged_filtered["month"], y=merged_filtered["cost"]/1000, name="Cost", mode="lines+markers"))
    fig.update_layout(xaxis_title="Month", yaxis_title="Amount (000s)", hovermode="x unified", height=400)
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Revenue by Department")
    dept_monthly = revenue_filtered.groupby(["month", "department"])["amount"].sum().reset_index()
    fig2 = px.bar(dept_monthly, x="month", y="amount", color="department", barmode="stack")
    fig2.update_layout(xaxis_title="Month", yaxis_title="Revenue", height=400)
    st.plotly_chart(fig2, use_container_width=True)

with tab3:
    st.subheader("Monthly Summary")
    st.dataframe(merged_filtered, use_container_width=True)
