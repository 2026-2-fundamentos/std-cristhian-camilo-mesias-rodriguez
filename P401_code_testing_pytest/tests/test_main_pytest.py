"""Pruebas de src/main.py escritas con pytest."""

import importlib.util
from pathlib import Path

import pandas as pd
import pytest

ACTIVITY_DIR = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("p401_main", ACTIVITY_DIR / "src" / "main.py")
main = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(main)


@pytest.fixture
def drivers():
    return pd.DataFrame(
        {
            "driverId": [10, 11, 12],
            "name": ["Ana", "Luis", "Eva"],
            "certified": ["N", "Y", "Y"],
        }
    )


@pytest.fixture
def timesheet():
    return pd.DataFrame(
        {
            "driverId": [10, 11, 11, 12, 12],
            "week": [1, 1, 2, 1, 2],
            "hours-logged": [70, 50, 40, 10, 20],
            "miles-logged": [3300, 3000, 2000, 500, 600],
        }
    )


def test_filter_certified_keeps_only_certified_drivers(drivers):
    assert main.filter_certified(drivers)["driverId"].tolist() == [11, 12]


def test_compute_totals_sums_hours_and_miles(timesheet):
    totals = main.compute_totals(timesheet).set_index("driverId")
    assert totals.loc[11, "hours-logged"] == 90
    assert totals.loc[12, "miles-logged"] == 1100


def test_certified_driver_totals(drivers, timesheet):
    expected = pd.DataFrame(
        {
            "driverId": [11, 12],
            "name": ["Luis", "Eva"],
            "hours-logged": [90, 30],
            "miles-logged": [5000, 1100],
        }
    )
    pd.testing.assert_frame_equal(
        main.compute_certified_driver_totals(drivers, timesheet), expected
    )


@pytest.mark.parametrize("certified", ["N", "n", ""])
def test_non_certified_values_are_excluded(drivers, timesheet, certified):
    drivers["certified"] = certified
    assert main.compute_certified_driver_totals(drivers, timesheet).empty


def test_save_writes_csv(tmp_path, drivers, timesheet):
    totals = main.compute_certified_driver_totals(drivers, timesheet)
    path = tmp_path / "nested" / "certified_driver_totals.csv"
    main.save(totals, path)
    pd.testing.assert_frame_equal(pd.read_csv(path), totals)


def test_real_data_contains_only_certified_drivers():
    drivers, timesheet = main.load_data(main.DRIVERS_FILE, main.TIMESHEET_FILE)
    totals = main.compute_certified_driver_totals(drivers, timesheet)
    certified_ids = set(drivers.loc[drivers["certified"] == "Y", "driverId"])
    assert set(totals["driverId"]) <= certified_ids
    assert (totals[["hours-logged", "miles-logged"]] >= 0).all().all()
