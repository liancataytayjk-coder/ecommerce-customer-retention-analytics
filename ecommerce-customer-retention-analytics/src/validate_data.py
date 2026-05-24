from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = [
    "data/processed/dashboard/dash_kpi_summary.csv",
    "data/processed/dashboard/dash_churn_risk.csv",
    "data/processed/dashboard/dash_segment_profile.csv",
    "data/processed/dashboard/dash_revenue_trend.csv",
    "data/processed/rfm/customer_rfm_enriched_final.csv",
]

def main() -> None:
    missing = [path for path in REQUIRED_FILES if not (ROOT / path).exists()]
    if missing:
        raise FileNotFoundError(f"Missing required files: {missing}")

    for path in REQUIRED_FILES:
        df = pd.read_csv(ROOT / path)
        if df.empty:
            raise ValueError(f"{path} is empty")
        print(f"OK: {path} -> {df.shape[0]:,} rows x {df.shape[1]:,} columns")

if __name__ == "__main__":
    main()
