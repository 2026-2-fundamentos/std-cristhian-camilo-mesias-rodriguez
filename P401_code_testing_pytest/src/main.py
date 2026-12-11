from pathlib import Path

import pandas as pd

ACTIVITY_DIR = Path(__file__).resolve().parents[1]
DRIVERS_FILE = ACTIVITY_DIR / "data" / "drivers.csv"
TIMESHEET_FILE = ACTIVITY_DIR / "data" / "timesheet.csv"
OUTPUT_FILE = ACTIVITY_DIR / "submission" / "certified_driver_totals.csv"


def load_data(drivers_path, timesheet_path):
    return pd.read_csv(drivers_path), pd.read_csv(timesheet_path)


def filter_certified(drivers):
    return drivers[drivers["certified"] == "Y"]


def compute_totals(timesheet):
    return timesheet.groupby("driverId", as_index=False)[
        ["hours-logged", "miles-logged"]
    ].sum()


def compute_certified_driver_totals(drivers, timesheet):
    certified = filter_certified(drivers)[["driverId", "name"]]
    return (
        certified.merge(compute_totals(timesheet), on="driverId", how="inner")
        .sort_values("driverId")
        .reset_index(drop=True)
    )


def save(totals, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    totals.to_csv(path, index=False)


def main():
    drivers, timesheet = load_data(DRIVERS_FILE, TIMESHEET_FILE)
    totals = compute_certified_driver_totals(drivers, timesheet)
    save(totals, OUTPUT_FILE)
    return totals


if __name__ == "__main__":
    main()
