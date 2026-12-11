import csv
import json
from pathlib import Path

ACTIVITY_DIR = Path(__file__).resolve().parents[1]
INPUT_FILE = ACTIVITY_DIR / "data" / "drivers.csv"
OUTPUT_FILE = ACTIVITY_DIR / "submission" / "drivers.json"

FIELDS = ["driverId", "name", "certified", "wage-plan"]


def read_drivers(path):
    with open(path, encoding="utf-8", newline="") as file:
        return [{field: row[field] for field in FIELDS} for row in csv.DictReader(file)]


def write_json(records, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as file:
        json.dump(records, file, indent=4, ensure_ascii=False)


def main():
    write_json(read_drivers(INPUT_FILE), OUTPUT_FILE)


if __name__ == "__main__":
    main()
