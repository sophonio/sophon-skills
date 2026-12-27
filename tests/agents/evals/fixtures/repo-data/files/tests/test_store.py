import unittest
from datetime import datetime, timezone

from hours import store

MONDAY = datetime(2026, 11, 9, tzinfo=timezone.utc)


class RecordingConnection:
    """Stands in for a database connection and records what is executed."""

    def __init__(self, row=None):
        self.row = row
        self.executed = []
        self.commits = 0

    def cursor(self):
        return self

    def __enter__(self):
        return self

    def __exit__(self, *error):
        return False

    def execute(self, sql, values):
        self.executed.append((sql, values))

    def fetchone(self):
        return self.row

    def commit(self):
        self.commits += 1


class StoreTest(unittest.TestCase):
    def test_add_entry_inserts_one_row_and_commits(self):
        connection = RecordingConnection()
        store.add_entry(connection, "ada", MONDAY, 60)
        self.assertEqual(connection.executed[0][1], ("ada", MONDAY, 60))
        self.assertEqual(connection.commits, 1)

    def test_week_minutes_reads_seven_days(self):
        connection = RecordingConnection(row=(150,))
        self.assertEqual(store.week_minutes(connection, "ada", MONDAY), 150)
        owner, first, end = connection.executed[0][1]
        self.assertEqual((owner, (end - first).days), ("ada", 7))


if __name__ == "__main__":
    unittest.main()
