"""
Generate a data drift report for the AI381 Lab 5 churn datasets.

Reference dataset: data/churn_v1.csv
Current dataset:   data/churn_v2.csv
Output report:     reports/drift_report.html
"""

from pathlib import Path

import pandas as pd
from evidently import Report
from evidently.presets import DataDriftPreset

from src.schema import FEATURES, validate

PROJECT_DIR = Path(__file__).resolve().parent
REFERENCE_PATH = PROJECT_DIR / "data" / "churn_v1.csv"
CURRENT_PATH = PROJECT_DIR / "data" / "churn_v2_shifted.csv"
REPORT_DIR = PROJECT_DIR / "reports"
REPORT_PATH = REPORT_DIR / "drift_report.html"


def load_features(csv_path: Path) -> pd.DataFrame:
    """Load a dataset, apply the project's schema renames, and keep model features."""
    if not csv_path.exists():
        raise FileNotFoundError(f"Dataset not found: {csv_path}")

    dataframe = pd.read_csv(csv_path)
    dataframe = validate(dataframe, need_target=True)

    # Compare the model input features only.
    # customer_id is an identifier, and churn is the target label.
    return dataframe[FEATURES].copy()


def main() -> None:
    reference_data = load_features(REFERENCE_PATH)
    current_data = load_features(CURRENT_PATH)

    print(f"Reference dataset: {len(reference_data)} rows")
    print(f"Current dataset:   {len(current_data)} rows")
    print(f"Features compared: {FEATURES}")

    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    drift_report = Report(metrics=[DataDriftPreset()])
    snapshot = drift_report.run(
        reference_data=reference_data,
        current_data=current_data,
    )
    snapshot.save_html(str(REPORT_PATH))

    print("\nData drift report created successfully:")
    print(REPORT_PATH)


if __name__ == "__main__":
        main()
print("\nReport saved successfully:", REPORT_PATH)        