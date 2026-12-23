"""Unit tests for the equality-analysis CSV validator."""
import csv
import tempfile
import unittest
from pathlib import Path

from validate_equality_data import validate_equality_csv


class EqualityCsvValidationTests(unittest.TestCase):
    def write_csv(self, rows, columns=None):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        path = Path(directory.name) / "equality.csv"
        fieldnames = columns or ["Factory", "Job Role", "Equality Score", "Equality class"]
        with path.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(rows)
        return path

    def test_blank_classes_are_reported_but_not_inferred_or_rejected(self):
        path = self.write_csv([
            {"Factory": "Factory A", "Job Role": "Engineer", "Equality Score": "-5", "Equality class": ""},
            {"Factory": "Factory B", "Job Role": "Manager", "Equality Score": "3", "Equality class": ""},
        ])
        report = validate_equality_csv(path)
        self.assertTrue(report["data_valid"])
        self.assertEqual(report["row_count"], 2)
        self.assertEqual(report["unclassified_rows"], 2)

    def test_non_numeric_scores_are_reported(self):
        path = self.write_csv([
            {"Factory": "Factory A", "Job Role": "Engineer", "Equality Score": "unknown", "Equality class": ""},
        ])
        report = validate_equality_csv(path)
        self.assertFalse(report["data_valid"])
        self.assertEqual(report["invalid_score_rows"], [2])

    def test_non_finite_scores_are_reported(self):
        for score in ("NaN", "Infinity", "-Infinity"):
            with self.subTest(score=score):
                path = self.write_csv([
                    {"Factory": "Factory A", "Job Role": "Engineer", "Equality Score": score, "Equality class": ""},
                ])
                report = validate_equality_csv(path)
                self.assertFalse(report["data_valid"])
                self.assertEqual(report["invalid_score_rows"], [2])

    def test_duplicate_factory_role_pairs_are_reported(self):
        row = {"Factory": "Factory A", "Job Role": "Engineer", "Equality Score": "-5", "Equality class": ""}
        report = validate_equality_csv(self.write_csv([row, row]))
        self.assertFalse(report["data_valid"])
        self.assertEqual(len(report["duplicate_pairs"]), 1)

    def test_missing_required_column_is_reported(self):
        path = self.write_csv(
            [{"Factory": "Factory A", "Job Role": "Engineer", "Equality Score": "5"}],
            columns=["Factory", "Job Role", "Equality Score"],
        )
        report = validate_equality_csv(path)
        self.assertFalse(report["schema_valid"])
        self.assertIn("Equality class", report["missing_columns"])


if __name__ == "__main__":
    unittest.main()
