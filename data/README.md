# Data Dictionary

## revenue_monthly.csv


| Column         | Type   | Description                                      |
| -------------- | ------ | ------------------------------------------------ |
| month          | date   | First day of month (YYYY-MM-01)                  |
| department     | string | General Medicine, Diagnostics, Surgery, Pharmacy |
| revenue_type   | string | consultation, procedures, diagnostics, pharmacy  |
| amount         | float  | Revenue in local currency                        |
| patient_volume | int    | Number of patients/transactions                  |


## costs_monthly.csv


| Column        | Type   | Description                                 |
| ------------- | ------ | ------------------------------------------- |
| month         | date   | First day of month (YYYY-MM-01)             |
| cost_category | string | staff, supplies, equipment, overhead, admin |
| department    | string | Department or "All" for facility-wide       |
| amount        | float  | Cost in local currency                      |


## patient_metrics.csv


| Column                | Type   | Description                     |
| --------------------- | ------ | ------------------------------- |
| month                 | date   | First day of month (YYYY-MM-01) |
| department            | string | Department name                 |
| visits                | int    | Total patient visits            |
| procedures            | int    | Total procedures performed      |
| avg_revenue_per_visit | float  | Average revenue per visit       |

---

## Processed Outputs (data/processed/)

| File                    | Description                                      |
| ----------------------- | ------------------------------------------------ |
| revenue_clean.csv       | Revenue data after null handling and deduplication |
| costs_clean.csv         | Costs data after null handling                   |
| patient_metrics_clean.csv | Patient metrics after null handling             |
| monthly_summary.csv     | Aggregated monthly revenue, cost, margin, revenue per visit |
