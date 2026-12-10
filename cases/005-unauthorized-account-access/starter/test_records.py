import unittest
from records import Principal, read_record

class AccountIsolationTests(unittest.TestCase):
    def test_owner_can_read(self):
        self.assertEqual(read_record(Principal("reader-a"), "r1"),
                         (200, {"id": "r1", "title": "The Quiet Hours"}))

    def test_second_owner_can_read(self):
        self.assertEqual(read_record(Principal("reader-b"), "r2"),
                         (200, {"id": "r2", "title": "Paper Moons"}))

    def test_other_account_denied(self):
        self.assertEqual(read_record(Principal("reader-a"), "r2"),
                         (404, {"error": "Not found"}))

    def test_reverse_access_denied(self):
        self.assertEqual(read_record(Principal("reader-b"), "r1"),
                         (404, {"error": "Not found"}))

    def test_missing_identity(self):
        self.assertEqual(read_record(None, "r1"),
                         (401, {"error": "Authentication required"}))

    def test_unknown_record_indistinguishable_from_denial(self):
        p = Principal("reader-a")
        self.assertEqual(read_record(p, "missing"), read_record(p, "r2"))

    def test_unknown_account_denied(self):
        self.assertEqual(read_record(Principal("reader-c"), "r1"),
                         (404, {"error": "Not found"}))

    def test_owner_field_not_exposed(self):
        self.assertNotIn("owner", read_record(Principal("reader-a"), "r1")[1])

if __name__ == "__main__":
    unittest.main()
