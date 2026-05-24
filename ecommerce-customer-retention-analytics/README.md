# E-commerce Customer Retention Analytics

An end-to-end portfolio analytics project using Brazilian e-commerce transaction data to segment customers, quantify retention, identify churn risk, and prepare executive dashboard outputs in Tableau.

## Portfolio objective

This project converts raw marketplace order data into decision-ready customer intelligence. It focuses on three business questions:

1. Which customer segments generate the most revenue and profit proxy?
2. Where is churn risk concentrated by segment, cohort, geography, and product category?
3. What retention patterns should leadership monitor month over month?

## Target stack

- **Python**: ETL, customer-level feature engineering, RFM scoring, churn-risk logic
- **Pandas / NumPy**: data transformation and KPI computation
- **Tableau Public**: executive dashboard and interactive reporting
- **GitHub Actions**: lightweight validation workflow
- **CSV analytics layer**: dashboard-ready fact and aggregate tables

## Key metrics from the prepared dashboard layer

| Metric | Value |
|---|---:|
| Total customers | 93,358 |
| Total revenue | $19,881,945 |
| Profit proxy | $17,569,646 |
| Average order value | $207 |
| Average customer revenue | $213 |
| Churn rate | 59.10% |
| Champions share | 6.90% |
| At-risk share | 14.00% |

## Repository structure

```text
.
├── data/
│   ├── raw/                         # Source Olist-style marketplace datasets
│   └── processed/
│       ├── rfm/                     # Customer-level RFM and cohort outputs
│       └── dashboard/               # Tableau-ready aggregate tables
├── docs/
│   ├── business_summary.md
│   └── data_dictionary.md
├── reports/
│   └── tableau/tableau_public_link.txt
├── src/
│   ├── validate_data.py
│   └── summarize_kpis.py
├── requirements.txt
├── pyproject.toml
└── .github/workflows/python-ci.yml
```

## Tableau dashboard

Dashboard link:

https://public.tableau.com/app/profile/lian.cataytay/viz/2-E-CommerceCustomerSegmentationandRetentionAnalysis/Home?publish=yes

## How to run locally

```bash
python -m venv .venv
. .venv/Scripts/activate
pip install -r requirements.txt
python src/validate_data.py
python src/summarize_kpis.py
```

## Dashboard-ready outputs

The `data/processed/dashboard` folder contains curated CSVs for Tableau:

- `dash_kpi_summary.csv`
- `dash_churn_risk.csv`
- `dash_segment_profile.csv`
- `dash_revenue_trend.csv`
- `dash_product_category.csv`
- `dash_state_performance.csv`
- `dash_cohort_long.csv`
- `dash_rfm_heatmap.csv`
- `dash_category_x_segment.csv`

## Business value

This project demonstrates practical analytics work: transforming transactional data into customer segments, retention cohorts, churn-risk indicators, and executive dashboard tables.
