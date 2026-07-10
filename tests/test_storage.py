import tempfile
import unittest
from pathlib import Path

from src.storage import append_entry, load_entries


class StorageTests(unittest.TestCase):
    def test_append_and_load_entries(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            csv_path = Path(tmpdir) / "training_log.csv"

            entry = {
                "date": "2026-07-13",
                "week": 1,
                "day": "Montag",
                "plan": "Breakdance",
                "status": "✅ Ja",
                "quality": 5,
                "notes": "Great session",
            }

            append_entry(entry, csv_path=csv_path)
            entries = load_entries(csv_path=csv_path)

            self.assertEqual(len(entries), 1)
            self.assertEqual(entries[0]["plan"], "Breakdance")
            self.assertEqual(entries[0]["quality"], 5)


if __name__ == "__main__":
    unittest.main()
