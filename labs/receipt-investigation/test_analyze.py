import json
import unittest
from pathlib import Path
from analyze import summarize

class InvestigationTests(unittest.TestCase):
    def test_fixture(self):
        rows = json.loads(Path(__file__).with_name("events.json").read_text())
        result = summarize(rows)
        self.assertEqual(result["R-17"]["first_error"]["component"], "inventory")
        self.assertIsNone(result["R-18"]["first_error"])
        self.assertEqual(result["R-17"]["explicit_denials"], [])
        self.assertEqual(result, summarize(list(reversed(rows))))

    def test_denial_is_separate_from_error(self):
        row = {"request":"R-19", "sequence":1, "component":"authorization", "outcome":"denied"}
        self.assertEqual(summarize([row])["R-19"]["explicit_denials"], [row])
        self.assertIsNone(summarize([row])["R-19"]["first_error"])

    def test_invalid_and_duplicate_records(self):
        row = {"request":"R-19", "sequence":1, "component":"authorization", "outcome":"ok"}
        for sample in ([{}], [row, row], [{**row, "sequence": True}], [{**row, "outcome": None}]):
            with self.subTest(sample=sample), self.assertRaises(ValueError):
                summarize(sample)
