"""Run analysis and generate figures. Execute from project root."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

BASE = Path(__file__).resolve().parent.parent
RAW = BASE / "data" / "raw"
PROCESSED = BASE / "data" / "processed"
FIGURES = BASE / "outputs" / "figures"
REPORTS = BASE / "outputs" / "reports"
FIGURES.mkdir(parents=True, exist_ok=True)
REPORTS.mkdir(parents=True, exist_ok=True)
PROCESSED.mkdir(parents=True, exist_ok=True)

sns.set_theme(style="whitegrid", palette="muted", font_scale=1.1)
plt.rcParams["figure.dpi"] = 120

revenue = pd.read_csv(RAW / "revenue_monthly.csv", parse_dates=["month"])
costs = pd.read_csv(RAW / "costs_monthly.csv", parse_dates=["month"])
patient_metrics = pd.read_csv(RAW / "patient_metrics.csv", parse_dates=["month"])

revenue_clean = revenue.drop_duplicates().copy()
revenue_clean["amount"] = revenue_clean["amount"].fillna(0)
revenue_clean["patient_volume"] = revenue_clean["patient_volume"].fillna(0)
revenue_clean = revenue_clean[revenue_clean["month"].notna()]

costs_clean = costs.copy()
costs_clean["amount"] = costs_clean["amount"].fillna(0)
costs_clean = costs_clean[costs_clean["month"].notna()]

patient_clean = patient_metrics.copy()
for c in ["visits", "procedures", "avg_revenue_per_visit"]:
    patient_clean[c] = patient_clean[c].fillna(0)
patient_clean = patient_clean[patient_clean["month"].notna()]

revenue_clean.to_csv(PROCESSED / "revenue_clean.csv", index=False)
costs_clean.to_csv(PROCESSED / "costs_clean.csv", index=False)
patient_clean.to_csv(PROCESSED / "patient_metrics_clean.csv", index=False)

rev_monthly = revenue_clean.groupby("month").agg({"amount": "sum", "patient_volume": "sum"}).reset_index()
rev_monthly.columns = ["month", "revenue", "patients"]
cost_monthly = costs_clean.groupby("month")["amount"].sum().reset_index()
cost_monthly.columns = ["month", "cost"]
merged = rev_monthly.merge(cost_monthly, on="month")
merged["operating_margin"] = (merged["revenue"] - merged["cost"]) / merged["revenue"] * 100
merged["revenue_per_visit"] = merged["revenue"] / merged["patients"].replace(0, np.nan)
merged.to_csv(PROCESSED / "monthly_summary.csv", index=False)

y1 = merged[merged["month"].dt.year == 2022]
y2 = merged[merged["month"].dt.year == 2023]
yoy_rev = (y2["revenue"].sum() - y1["revenue"].sum()) / y1["revenue"].sum() * 100
yoy_cost = (y2["cost"].sum() - y1["cost"].sum()) / y1["cost"].sum() * 100

base_rev = merged["revenue"].sum()
base_cost = merged["cost"].sum()
base_margin = (base_rev - base_cost) / base_rev * 100

scenarios = pd.DataFrame({
    "Scenario": ["Base", "Optimistic", "Pessimistic"],
    "Revenue": [base_rev, base_rev * 1.15, base_rev * 0.88],
    "Cost": [base_cost, base_cost * 1.02, base_cost * 0.95]
})
scenarios["Operating_Income"] = scenarios["Revenue"] - scenarios["Cost"]
scenarios["Margin"] = scenarios["Operating_Income"] / scenarios["Revenue"] * 100

kpis = [
    ("Revenue (24mo)", f"{base_rev/1e6:.2f}M"),
    ("Operating Margin", f"{base_margin:.1f}%"),
    ("YoY Revenue Growth", f"{yoy_rev:.1f}%"),
    ("YoY Cost Growth", f"{yoy_cost:.1f}%"),
    ("Avg Revenue/Visit", f"{merged['revenue_per_visit'].mean():.0f}")
]

fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(merged["month"], merged["revenue"] / 1000, label="Revenue", marker="o", markersize=4)
ax.plot(merged["month"], merged["cost"] / 1000, label="Cost", marker="s", markersize=4)
ax.set_xlabel("Month")
ax.set_ylabel("Amount (000s)")
ax.set_title("Revenue vs Cost Trend")
ax.legend()
ax.tick_params(axis="x", rotation=45)
plt.tight_layout()
plt.savefig(FIGURES / "revenue_cost_trend.png", bbox_inches="tight", dpi=150)
plt.close()

cost_totals = costs_clean.groupby("cost_category")["amount"].sum().sort_values(ascending=False)
fig, ax = plt.subplots(figsize=(8, 6))
colors = sns.color_palette("muted", len(cost_totals))
ax.pie(cost_totals, labels=cost_totals.index, autopct="%1.1f%%", startangle=90, colors=colors)
ax.set_title("Cost Structure Breakdown")
plt.tight_layout()
plt.savefig(FIGURES / "cost_structure.png", bbox_inches="tight", dpi=150)
plt.close()

dept_totals = revenue_clean.groupby("department")["amount"].sum().sort_values(ascending=True)
fig, ax = plt.subplots(figsize=(8, 5))
dept_totals.plot(kind="barh", ax=ax, color=sns.color_palette("muted", len(dept_totals)))
ax.set_xlabel("Revenue (000s)")
ax.set_ylabel("Department")
ax.set_title("Revenue by Department")
ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f"{x/1000:.0f}K"))
plt.tight_layout()
plt.savefig(FIGURES / "department_revenue.png", bbox_inches="tight", dpi=150)
plt.close()

fig, ax = plt.subplots(figsize=(8, 4))
ax.axis("off")
table = ax.table(cellText=[[k, v] for k, v in kpis], colLabels=["KPI", "Value"], loc="center", cellLoc="center")
table.auto_set_font_size(False)
table.set_fontsize(11)
table.scale(1.2, 2)
ax.set_title("Key Performance Indicators", fontsize=14, pad=20)
plt.tight_layout()
plt.savefig(FIGURES / "kpi_dashboard.png", bbox_inches="tight", dpi=150)
plt.close()

fig, ax = plt.subplots(figsize=(8, 5))
x = np.arange(len(scenarios))
width = 0.35
ax.bar(x - width/2, scenarios["Revenue"]/1e6, width, label="Revenue")
ax.bar(x + width/2, scenarios["Cost"]/1e6, width, label="Cost")
ax.set_xticks(x)
ax.set_xticklabels(scenarios["Scenario"])
ax.set_ylabel("Amount (M)")
ax.set_title("Scenario Analysis: Base vs Optimistic vs Pessimistic")
ax.legend()
plt.tight_layout()
plt.savefig(FIGURES / "scenario_analysis.png", bbox_inches="tight", dpi=150)
plt.close()

rev_monthly_ser = revenue_clean.groupby("month")["amount"].sum()
y1_avg = rev_monthly_ser[rev_monthly_ser.index.year == 2022].mean()
y2_avg = rev_monthly_ser[rev_monthly_ser.index.year == 2023].mean()
yoy_pct = (y2_avg - y1_avg) / y1_avg * 100

fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(["2022", "2023"], [y1_avg/1e6, y2_avg/1e6], color=sns.color_palette("muted", 2))
ax.set_ylabel("Avg Monthly Revenue (M)")
ax.set_title(f"Year-over-Year Revenue Growth ({yoy_pct:.1f}%)")
for b in bars:
    ax.text(b.get_x() + b.get_width()/2, b.get_height() + 0.02, f"{b.get_height():.2f}M", ha="center", fontsize=9)
plt.tight_layout()
plt.savefig(FIGURES / "yoy_growth.png", bbox_inches="tight", dpi=150)
plt.close()

with pd.ExcelWriter(REPORTS / "financial_summary.xlsx", engine="openpyxl") as w:
    merged.to_excel(w, sheet_name="Monthly Summary", index=False)
    scenarios.to_excel(w, sheet_name="Scenario Analysis", index=False)
    pd.DataFrame(kpis, columns=["KPI", "Value"]).to_excel(w, sheet_name="KPIs", index=False)
    assumptions = pd.DataFrame({
        "Assumption": ["Optimistic: +15% revenue, +2% cost", "Pessimistic: -12% revenue, -5% cost"],
        "Rationale": ["Volume growth + pricing", "Volume decline + cost cuts"]
    })
    assumptions.to_excel(w, sheet_name="Assumptions", index=False)

print("Figures and Excel report saved to outputs/")
