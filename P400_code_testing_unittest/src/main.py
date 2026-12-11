from pathlib import Path

import pandas as pd

ACTIVITY_DIR = Path(__file__).resolve().parents[1]
INPUT_FILE = ACTIVITY_DIR / "data" / "daily_operations.csv"
OUTPUT_FILE = ACTIVITY_DIR / "submission" / "factory_totals.csv"

REQUIRED_COLUMNS = {"factory_id", "machine_id", "daily_units_produced"}


def load_operations(path):
    return pd.read_csv(path)


def compute_factory_totals(operations):
    missing = REQUIRED_COLUMNS - set(operations.columns)
    if missing:
        raise ValueError(f"Faltan columnas requeridas: {sorted(missing)}")

    return (
        operations.groupby("factory_id", as_index=False)["daily_units_produced"]
        .sum()
        .rename(columns={"daily_units_produced": "total_units_produced"})
        .sort_values("factory_id")
        .reset_index(drop=True)
    )


def save_factory_totals(totals, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    totals.to_csv(path, index=False)


def main():
    totals = compute_factory_totals(load_operations(INPUT_FILE))
    save_factory_totals(totals, OUTPUT_FILE)
    return totals


if __name__ == "__main__":
    main()
