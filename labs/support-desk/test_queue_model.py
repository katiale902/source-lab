import unittest
from queue_model import change_status

class QueueTests(unittest.TestCase):
    def test_project_isolation(self):
        tickets = {("shop","T-01"): "open", ("magazine","T-01"): "open"}
        change_status(tickets,"shop","T-01","open","resolved")
        self.assertEqual(tickets[("magazine","T-01")],"open")
        self.assertEqual(tickets[("shop","T-01")],"resolved")

    def test_stale_and_invalid(self):
        tickets = {("shop","T-01"): "waiting"}
        for expected, target in (("open","resolved"),("waiting","unknown")):
            with self.assertRaises(ValueError):
                change_status(tickets,"shop","T-01",expected,target)
        self.assertEqual(tickets[("shop","T-01")],"waiting")

if __name__ == "__main__":
    unittest.main()
