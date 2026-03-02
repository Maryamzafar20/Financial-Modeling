
-- Revenue: handle nulls, remove duplicates
CREATE TABLE IF NOT EXISTS revenue_clean AS
SELECT DISTINCT
    month,
    department,
    revenue_type,
    COALESCE(amount, 0) AS amount,
    COALESCE(patient_volume, 0) AS patient_volume
FROM revenue_monthly
WHERE month IS NOT NULL;

-- Monthly revenue totals
CREATE TABLE IF NOT EXISTS revenue_monthly_totals AS
SELECT
    strftime('%Y-%m', month) AS month_key,
    month,
    SUM(amount) AS total_revenue,
    SUM(patient_volume) AS total_patients
FROM revenue_clean
GROUP BY month;

-- Costs: handle nulls, aggregate by month and category
CREATE TABLE IF NOT EXISTS costs_clean AS
SELECT
    month,
    cost_category,
    department,
    COALESCE(amount, 0) AS amount
FROM costs_monthly
WHERE month IS NOT NULL;

-- Monthly cost totals by category
CREATE TABLE IF NOT EXISTS costs_monthly_totals AS
SELECT
    strftime('%Y-%m', month) AS month_key,
    month,
    cost_category,
    SUM(amount) AS amount
FROM costs_clean
GROUP BY month, cost_category;

-- Patient metrics: handle nulls
CREATE TABLE IF NOT EXISTS patient_metrics_clean AS
SELECT
    month,
    department,
    COALESCE(visits, 0) AS visits,
    COALESCE(procedures, 0) AS procedures,
    COALESCE(avg_revenue_per_visit, 0) AS avg_revenue_per_visit
FROM patient_metrics
WHERE month IS NOT NULL;
