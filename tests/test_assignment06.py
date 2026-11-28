"""The eight shared Assignment 06 cases for the code implementation."""
import unittest
from decimal import Decimal
import json
import tempfile
from pathlib import Path

import app
from expenses import make_expense, total_expenses


class Assignment06Cases(unittest.TestCase):
    def test_01_normal_expense(self):
        self.assertEqual(make_expense("12.50", "lunch"), {"amount": "12.50", "description": "lunch"})

    def test_02_repeated_expense_updates_total(self):
        records = [make_expense("12.50", "lunch"), make_expense("2.25", "bus")]
        self.assertEqual(total_expenses(records), Decimal("14.75"))

    def test_03_minimum_amount_and_trim(self):
        record = make_expense("0.01", " tea ")
        self.assertEqual(record["description"], "tea")
        self.assertEqual(total_expenses([make_expense("12.50", "lunch"), make_expense("2.25", "bus"), record]), Decimal("14.76"))

    def test_04_zero_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "greater than zero"):
            make_expense("0", "bad zero")

    def test_05_negative_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "greater than zero"):
            make_expense("-1", "negative")

    def test_06_non_numeric_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "valid decimal"):
            make_expense("abc", "invalid number")

    def test_07_more_than_two_decimals_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "at most two"):
            make_expense("1.005", "too precise")

    def test_08_blank_description_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "must not be empty"):
            make_expense("1.00", "   ")

    def test_malformed_saved_record_is_reported_clearly(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "expenses.json"
            path.write_text(json.dumps([{"amount": "1.00"}]), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "record 1 must contain amount and description"):
                app.load_expenses(path)

    def test_non_text_saved_description_is_reported_clearly(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "expenses.json"
            path.write_text(json.dumps([{"amount": "1.00", "description": None}]), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "record 1 description must be text"):
                app.load_expenses(path)

    def test_list_formats_large_decimal_without_float_rounding(self):
        record = make_expense("999999999999999.99", "large")
        self.assertEqual(record["amount"], "999999999999999.99")


if __name__ == "__main__":
    unittest.main()
