import sqlite3
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class IntegrityTests(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        self.db.executescript((ROOT / "starter" / "fixture.sql").read_text())
        self.db.executescript((ROOT / "solution" / "repair.sql").read_text())

    def test_valid_records_preserved(self):
        self.assertEqual(self.db.execute("SELECT id, book_id, member_id, status FROM reservations ORDER BY id").fetchall(),
                         [(101,1,1,"active"),(102,2,2,"cancelled")])

    def test_evidence_preserved(self):
        self.assertEqual(self.db.execute("SELECT id,book_id,member_id,status FROM reservation_review ORDER BY id").fetchall(),
                         [(103,99,1,"active"),(104,1,1,"active"),(105,3,2,"unknown")])
        self.assertEqual(self.db.execute("SELECT count(*) FROM reservations").fetchone()[0] +
                         self.db.execute("SELECT count(*) FROM reservation_review").fetchone()[0], 5)

    def test_no_foreign_key_violations(self):
        self.assertEqual(self.db.execute("PRAGMA foreign_keys").fetchone()[0], 1)
        self.assertEqual(self.db.execute("PRAGMA foreign_key_check").fetchall(), [])

    def test_reject_missing_book(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("INSERT INTO reservations VALUES (201,99,1,'active')")

    def test_reject_missing_member(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("INSERT INTO reservations VALUES (201,1,99,'active')")

    def test_reject_duplicate_active(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("INSERT INTO reservations VALUES (201,1,1,'active')")

    def test_reject_invalid_status(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("INSERT INTO reservations VALUES (201,3,1,'unknown')")

    def test_cancelled_history_allowed(self):
        self.db.execute("INSERT INTO reservations VALUES (201,1,1,'cancelled')")
        self.assertEqual(self.db.execute("SELECT count(*) FROM reservations").fetchone()[0], 3)

if __name__ == "__main__":
    unittest.main()
