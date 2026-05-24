# Data Dictionary

## Raw source tables

| File | Description |
|---|---|
| `olist_customers_dataset.csv` | Customer ID, unique customer ID, city, state, and ZIP prefix |
| `olist_orders_dataset.csv` | Order lifecycle timestamps and order status |
| `olist_order_items_dataset.csv` | Product, seller, price, freight, and item-level order data |
| `olist_order_payments_dataset.csv` | Payment method, installments, and payment amount |
| `olist_order_reviews_dataset.csv` | Review score and optional review text |
| `olist_products_dataset.csv` | Product category and product attributes |
| `olist_sellers_dataset.csv` | Seller location attributes |
| `olist_geolocation_dataset.csv` | ZIP-level geolocation reference data |
| `product_category_name_translation.csv` | Product category translations |

## Processed dashboard tables

| File | Grain | Purpose |
|---|---|---|
| `dash_kpi_summary.csv` | One row | Executive headline KPIs |
| `dash_churn_risk.csv` | Segment | Churn exposure and revenue at risk |
| `dash_segment_profile.csv` | Segment | Segment-level customer, revenue, and RFM profile |
| `dash_revenue_trend.csv` | Month | Revenue, order, customer, and review trend |
| `dash_product_category.csv` | Product category | Category-level revenue and review performance |
| `dash_state_performance.csv` | Customer state | Geographic customer and revenue performance |
| `dash_cohort_long.csv` | Cohort month x cohort index | Retention and revenue by cohort age |
| `dash_rfm_heatmap.csv` | R score x F score | Customer distribution and churn pattern |
| `dash_category_x_segment.csv` | Segment x product category | Category performance by customer segment |
