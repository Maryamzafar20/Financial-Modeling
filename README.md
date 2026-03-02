# Financial Modeling — Healthcare Case Study

A data-driven financial analysis of a multi-specialty healthcare facility, demonstrating cost structure analysis, revenue performance, KPI development, and scenario modeling to support strategic decision-making.

---

## Purpose of the Project

This project was undertaken to:

1. **Translate raw financial data into actionable insights** — Healthcare facilities generate large volumes of revenue, cost, and operational data. This analysis demonstrates the ability to clean, structure, and model such data to answer key business questions.

2. **Support strategic planning with scenario analysis** — By building a financial model with Base, Optimistic, and Pessimistic scenarios, the project shows how data analysis can inform budgeting, resource allocation, and risk assessment.

3. **Showcase end-to-end analytics workflow** — From data preparation (SQL logic, null handling, deduplication) through modeling and visualization to stakeholder-ready deliverables (Excel reports, dashboards), the project reflects a complete analyst workflow.

4. **Apply financial modeling in a healthcare context** — Healthcare has unique cost structures (staff-heavy, supply chains, equipment) and revenue streams (consultations, procedures, diagnostics). This case study applies financial modeling principles to that domain.

---

## Overview

The analysis uses **24 months** of anonymized financial and operational data from a multi-specialty healthcare facility. The dataset includes:

- **Revenue** — Monthly revenue by department (General Medicine, Diagnostics, Surgery, Pharmacy) and type (consultation, procedures, diagnostics, pharmacy)
- **Costs** — Monthly costs by category (staff, supplies, equipment, overhead, admin)
- **Patient metrics** — Visits, procedures, and average revenue per visit by department

---

## Methodology

### Data Preparation

- **Null handling** — Missing values in amount, volume, and visit fields were filled with appropriate defaults (e.g., 0 for numeric fields) to ensure consistent aggregation
- **Deduplication** — Duplicate records were removed to avoid double-counting
- **Date formatting** — Month fields were standardized for time-series analysis
- **Output** — Cleaned datasets are saved to `data/processed/` for auditability and reuse

### Financial Model

- **Revenue aggregation** — Monthly totals by department and facility-wide
- **Cost aggregation** — Monthly totals by category
- **KPI calculation** — Operating margin, revenue per visit, cost per procedure, year-over-year growth
- **Scenario modeling** — Base (historical), Optimistic (+15% revenue, +2% cost), Pessimistic (-12% revenue, -5% cost)

### Model Assumptions

| Scenario    | Revenue Change | Cost Change | Rationale                          |
|------------|----------------|-------------|------------------------------------|
| Base       | —              | —           | Historical 24-month performance    |
| Optimistic | +15%           | +2%         | Volume growth, pricing improvement |
| Pessimistic | -12%           | -5%         | Volume decline, cost discipline     |

---

## Results & Discussion

### 1. Revenue vs Cost Trend

![Revenue vs Cost Trend](outputs/figures/revenue_cost_trend.png)

**Finding:** Revenue and costs move in parallel over the 24-month period, with revenue consistently above costs. Both show seasonal variation (e.g., higher activity in certain months) and a modest upward trend. The gap between revenue and cost represents operating income.

**Implication:** The facility maintains a positive operating margin. Monitoring this trend helps identify periods of margin compression or expansion and supports cash flow planning.

---

### 2. Cost Structure Breakdown

![Cost Structure](outputs/figures/cost_structure.png)

**Finding:** Staff costs dominate the cost structure (~45%), followed by supplies (~25%), equipment (~12%), overhead (~10%), and admin (~8%). This is typical for healthcare, where labor is the primary input.

**Implication:** Cost reduction efforts should focus on staff efficiency and supply chain optimization. Equipment and overhead are relatively fixed; admin costs are already lean.

---

### 3. Revenue by Department

![Department Revenue](outputs/figures/department_revenue.png)

**Finding:** Surgery generates the highest total revenue, followed by Diagnostics, General Medicine, and Pharmacy. Surgery typically has higher revenue per procedure; General Medicine and Pharmacy drive volume.

**Implication:** Department mix affects overall profitability. Growth strategies could target high-margin departments (Surgery, Diagnostics) while maintaining volume in General Medicine and Pharmacy.

---

### 4. Key Performance Indicators

![KPI Dashboard](outputs/figures/kpi_dashboard.png)

**Findings:**
- **Revenue (24mo)** — Total facility revenue over the analysis period
- **Operating Margin** — Percentage of revenue retained after operating costs
- **YoY Revenue Growth** — Year-over-year revenue change (2023 vs 2022)
- **YoY Cost Growth** — Year-over-year cost change
- **Avg Revenue/Visit** — Revenue per patient visit, a key utilization metric

**Implication:** These KPIs provide a snapshot of financial health. Positive YoY revenue growth with controlled cost growth indicates improving efficiency.

---

### 5. Scenario Analysis

![Scenario Analysis](outputs/figures/scenario_analysis.png)

**Finding:** The Optimistic scenario yields higher revenue and slightly higher costs, improving operating income. The Pessimistic scenario shows lower revenue but reduced costs, keeping the facility viable if volume declines.

**Implication:** Scenario analysis supports contingency planning. Even in a down case, cost discipline can preserve margins.

---

### 6. Year-over-Year Growth

![YoY Growth](outputs/figures/yoy_growth.png)

**Finding:** Average monthly revenue in 2023 is higher than in 2022, reflecting volume and/or pricing improvements.

**Implication:** YoY comparison validates growth assumptions and provides a baseline for future forecasting.

---

## Key Takeaways

- **Cost structure is staff-heavy** — Labor is the main cost driver; efficiency gains here have the largest impact
- **Revenue and costs track together** — Margin is relatively stable; growth requires revenue to outpace cost growth
- **Department mix matters** — Surgery and Diagnostics contribute disproportionately to revenue; volume in General Medicine and Pharmacy supports throughput
- **Scenario modeling supports planning** — Base, Optimistic, and Pessimistic cases help stakeholders prepare for different outcomes
- **YoY trends validate direction** — Positive growth in the analysis period supports continued investment and expansion planning

---

## Live Dashboard

An interactive Streamlit dashboard is available to explore the results:

- **Run locally:** `streamlit run dashboard.py` (after running the analysis)
- **Deployed:** Live version is available at [https://financial-modeling-maryam.streamlit.app/](https://financial-modeling-maryam.streamlit.app/)

The dashboard includes KPIs, all charts, interactive filters (year, department), and a data table.

---

## Tools Used

| Tool      | Use                                                                 |
|-----------|---------------------------------------------------------------------|
| Python    | Data loading, cleaning, financial modeling, visualization          |
| Streamlit | Interactive web dashboard                                          |
| SQL       | Data preparation logic (see `sql/data_prep.sql`)                   |
| Excel     | Summary export for stakeholder review (`outputs/reports/financial_summary.xlsx`) |

---

## Project Structure

```
├── data/
│   ├── raw/              # Source data (revenue, costs, patient metrics)
│   ├── processed/        # Cleaned data outputs
│   └── README.md         # Data dictionary
├── sql/
│   └── data_prep.sql     # Data cleaning & aggregation logic
├── notebooks/
│   └── healthcare_financial_model.ipynb
├── scripts/
│   └── run_analysis.py   # Run analysis & generate figures
├── outputs/
│   ├── figures/          # PNG charts
│   └── reports/          # Excel summary
├── dashboard.py          # Streamlit interactive dashboard
├── README.md
└── requirements.txt
```

---

## How to Run

1. Install dependencies: `pip install -r requirements.txt`
2. Run analysis: `python scripts/run_analysis.py`
3. Launch dashboard: `streamlit run dashboard.py`
4. Or open `notebooks/healthcare_financial_model.ipynb` in Jupyter and run all cells

The analysis reads from `data/raw/` and writes cleaned data to `data/processed/`, figures to `outputs/figures/`, and the Excel report to `outputs/reports/`. The dashboard reads from `data/processed/` and `outputs/figures/`.

---

## Author

**Maryam Zafar** — Data Analyst | Business Systems Analyst | ERP & CRM Data Specialist
GitHub: [maryamzafar20](https://github.com/maryamzafar20)