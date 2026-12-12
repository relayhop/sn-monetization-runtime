import json
import csv
import unittest
from pathlib import Path

class TestDataFlow(unittest.TestCase):
    def setUp(self):
        # Use the first available ledger file for testing
        self.ledger_dir = Path("data/ledger")
        self.tsv_file = sorted(self.ledger_dir.glob("*.tsv"))[0]
        self.json_file = self.tsv_file.with_suffix("_summary.json")

    def parse_tsv(self, tsv_path):
        with tsv_path.open("r", encoding="utf-8") as f:
            reader = csv.DictReader(f, delimiter="\t")
            return list(reader)

    def load_json(self, json_path):
        with json_path.open("r", encoding="utf-8") as f:
            return json.load(f)

    def test_tsv_vs_json_consistency(self):
        tsv_data = self.parse_tsv(self.tsv_file)
        json_data = self.load_json(self.json_file)

        # Basic sanity checks
        self.assertGreater(len(tsv_data), 0, "TSV file should contain rows")
        self.assertIn("total", json_data, "JSON summary must contain 'total'")
        self.assertIn("count", json_data, "JSON summary must contain 'count'")

        # Verify that count matches number of rows
        self.assertEqual(json_data["count"], len(tsv_data), "Count in JSON should match TSV row count")

        # Verify that total sum matches sum of 'amount' column (assuming integer)
        amount_sum = sum(int(row["amount"]) for row in tsv_data)
        self.assertEqual(json_data["total"], amount_sum, "Total in JSON should equal sum of 'amount' column")

        # Spot‑check a few fields for type consistency
        sample_row = tsv_data[0]
        for key, value in sample_row.items():
            # All TSV values are strings; ensure JSON summary keys are numeric where appropriate
            if key == "amount":
                self.assertIsInstance(int(value), int, "Amount should be convertible to int")

if __name__ == "__main__":
    unittest.main()
