from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
KPI_PATH = ROOT / "data/processed/dashboard/dash_kpi_summary.csv"

def money(value: float) -> str:
    return f"${value:,.0f}"

def main() -> None:
    kpis = pd.read_csv(KPI_PATH).iloc[0]

    print("E-commerce Customer Retention Analytics")
    print("-" * 48)
    print(f"Total customers:          {kpis['total_customers']:,.0f}")
    print(f"Total revenue:            {money(kpis['total_revenue'])}")
    print(f"Profit proxy:             {money(kpis['total_profit_proxy'])}")
    print(f"Average order value:      {money(kpis['avg_order_value'])}")
    print(f"Average customer revenue: {money(kpis['avg_customer_revenue'])}")
    print(f"Churn rate:               {kpis['churn_rate_pct']:.2f}%")
    print(f"Champions share:          {kpis['champions_pct']:.2f}%")
    print(f"At-risk share:            {kpis['at_risk_pct']:.2f}%")

if __name__ == "__main__":
    main()
