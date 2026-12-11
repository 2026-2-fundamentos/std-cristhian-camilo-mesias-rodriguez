"""Pruebas de calidad de datos con pytest y pandas."""

import importlib.util
from pathlib import Path

import pytest

ACTIVITY_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = ACTIVITY_DIR / "data"
_spec = importlib.util.spec_from_file_location("p402_main", ACTIVITY_DIR / "src" / "main.py")
main = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(main)


def failed_checks(report):
    return {check["check"] for check in report["checks"] if not check["passed"]}


def test_valid_export_passes_every_check():
    report = main.validate_file(DATA_DIR / "machine_throughput_export.csv")
    assert report["is_valid"], report
    assert report["rows"] > 0


@pytest.mark.parametrize(
    ("file_name", "expected_failure"),
    [
        ("invalid_schema.csv", "schema"),
        ("invalid_date.csv", "valid_dates"),
        ("invalid_duplicate_key.csv", "unique_key"),
        ("invalid_negative_production.csv", "non_negative_production"),
    ],
)
def test_invalid_exports_are_detected(file_name, expected_failure):
    report = main.validate_file(DATA_DIR / file_name)
    assert not report["is_valid"]
    assert expected_failure in failed_checks(report)


def test_export_has_expected_columns():
    df = main.load_export(DATA_DIR / "machine_throughput_export.csv")
    assert list(df.columns) == main.EXPECTED_COLUMNS


def test_export_identifiers_are_positive_integers():
    df = main.load_export(DATA_DIR / "machine_throughput_export.csv")
    for column in ["factory_id", "machine_id"]:
        assert df[column].dtype.kind == "i"
        assert (df[column] > 0).all()
