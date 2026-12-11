import json
from pathlib import Path

import pandas as pd

ACTIVITY_DIR = Path(__file__).resolve().parents[1]
INPUT_FILE = ACTIVITY_DIR / "data" / "machine_throughput_export.csv"
OUTPUT_FILE = ACTIVITY_DIR / "submission" / "validation_report.json"

EXPECTED_COLUMNS = ["factory_id", "machine_id", "daily_units_produced", "factory_date"]
PRIMARY_KEY = ["factory_id", "machine_id", "factory_date"]


def load_export(path):
    return pd.read_csv(path)


def check_schema(df):
    missing = [column for column in EXPECTED_COLUMNS if column not in df.columns]
    return {"check": "schema", "passed": not missing, "details": {"missing_columns": missing}}


def check_dates(df):
    if "factory_date" not in df.columns:
        return {"check": "valid_dates", "passed": False, "details": {"invalid_rows": None}}
    parsed = pd.to_datetime(df["factory_date"], format="%Y-%m-%d", errors="coerce")
    invalid = int(parsed.isna().sum())
    return {"check": "valid_dates", "passed": invalid == 0, "details": {"invalid_rows": invalid}}


def check_unique_key(df):
    if not set(PRIMARY_KEY).issubset(df.columns):
        return {"check": "unique_key", "passed": False, "details": {"duplicated_rows": None}}
    duplicated = int(df.duplicated(subset=PRIMARY_KEY).sum())
    return {"check": "unique_key", "passed": duplicated == 0, "details": {"duplicated_rows": duplicated}}


def check_non_negative_production(df):
    if "daily_units_produced" not in df.columns:
        return {"check": "non_negative_production", "passed": False, "details": {"negative_rows": None}}
    production = pd.to_numeric(df["daily_units_produced"], errors="coerce")
    negative = int((production < 0).sum() + production.isna().sum())
    return {"check": "non_negative_production", "passed": negative == 0, "details": {"negative_rows": negative}}


CHECKS = [check_schema, check_dates, check_unique_key, check_non_negative_production]


def validate(df):
    checks = [check(df) for check in CHECKS]
    return {
        "rows": int(len(df)),
        "columns": list(df.columns),
        "checks": checks,
        "is_valid": all(check["passed"] for check in checks),
    }


def validate_file(path):
    report = validate(load_export(path))
    report["file"] = Path(path).name
    return report


def save_report(report, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")


def main():
    report = validate_file(INPUT_FILE)
    save_report(report, OUTPUT_FILE)
    return report


if __name__ == "__main__":
    main()
