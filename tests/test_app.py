import json
import tempfile
import unittest
from pathlib import Path

import app


class ExpenseTrackerBaselineTests(unittest.TestCase):
    def test_missing_data_file_is_empty(self):
        with tempfile.TemporaryDirectory() as directory:
            self.assertEqual(app.load_expenses(Path(directory) / "expenses.json"), [])

    def test_save_and_load_round_trip(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "expenses.json"
            records = [{"amount": 4.25, "description": "tea"}]
            app.save_expenses(path, records)
            self.assertEqual(app.load_expenses(path), records)


if __name__ == "__main__":
    unittest.main()
