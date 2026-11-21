import json
from decimal import Decimal
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import app
from expenses import make_expense, total_expenses


class ExpenseTrackerTests(unittest.TestCase):
    def test_missing_data_file_is_empty(self):
        with tempfile.TemporaryDirectory() as directory:
            self.assertEqual(app.load_expenses(Path(directory) / "expenses.json"), [])

    def test_save_and_load_round_trip(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "expenses.json"
            records = [make_expense("4.25", " tea ")]
            app.save_expenses(path, records)
            self.assertEqual(app.load_expenses(path), records)

    def test_amount_must_be_positive_and_have_at_most_two_decimal_places(self):
        for amount in ("0", "-2.00", "NaN", "Infinity", "1.005", "not-a-number"):
            with self.subTest(amount=amount), self.assertRaises(ValueError):
                make_expense(amount, "lunch")

    def test_description_must_not_be_blank(self):
        with self.assertRaises(ValueError):
            make_expense("3.50", "   ")

    def test_total_is_exact_to_cents(self):
        records = [make_expense("0.10", "a"), make_expense("0.20", "b")]
        self.assertEqual(total_expenses(records), Decimal("0.30"))

    def test_failed_serialization_preserves_original_file(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "expenses.json"
            path.write_text('[{"amount": "8.00", "description": "old"}]', encoding="utf-8")
            with patch.object(app.json, "dump", side_effect=TypeError("simulated write failure")):
                with self.assertRaises(TypeError):
                    app.save_expenses(path, [{"not_json": object()}])
            self.assertEqual(json.loads(path.read_text(encoding="utf-8"))[0]["description"], "old")
            self.assertEqual(list(Path(directory).glob("*.tmp")), [])


if __name__ == "__main__":
    unittest.main()
