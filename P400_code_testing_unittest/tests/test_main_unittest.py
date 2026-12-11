"""Pruebas unitarias de src/main.py escritas con unittest."""

import importlib.util
import tempfile
import unittest
from pathlib import Path

import pandas as pd

ACTIVITY_DIR = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("p400_main", ACTIVITY_DIR / "src" / "main.py")
main = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(main)


class ComputeFactoryTotalsTest(unittest.TestCase):
    def setUp(self):
        self.operations = pd.DataFrame(
            {
                "factory_id": [1, 1, 2, 2],
                "machine_id": [1, 2, 1, 2],
                "daily_units_produced": [4770, 4533, 4700, 4600],
            }
        )

    def test_sums_units_by_factory(self):
        totals = main.compute_factory_totals(self.operations)
        self.assertEqual(totals["factory_id"].tolist(), [1, 2])
        self.assertEqual(totals["total_units_produced"].tolist(), [9303, 9300])

    def test_returns_one_row_per_factory(self):
        totals = main.compute_factory_totals(self.operations)
        self.assertEqual(len(totals), self.operations["factory_id"].nunique())

    def test_raises_when_columns_are_missing(self):
        with self.assertRaises(ValueError):
            main.compute_factory_totals(self.operations.drop(columns="daily_units_produced"))


class SaveFactoryTotalsTest(unittest.TestCase):
    def test_writes_csv_that_can_be_read_back(self):
        totals = pd.DataFrame({"factory_id": [1], "total_units_produced": [10]})
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "out" / "factory_totals.csv"
            main.save_factory_totals(totals, path)
            pd.testing.assert_frame_equal(pd.read_csv(path), totals)


if __name__ == "__main__":
    unittest.main()
