"""Disposable local SQLite investigation prompt."""
import sqlite3
from pathlib import Path

db = sqlite3.connect(":memory:")
try:
    db.executescript(Path(__file__).with_name("fixture.sql").read_text())
    print("Fictional database loaded. Enter SQL or quit.")
    while True:
        try:
            query = input("sql> ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if query.lower() == "quit":
            break
        if not query:
            continue
        try:
            cursor = db.execute(query)
            if cursor.description:
                print(" | ".join(column[0] for column in cursor.description))
                for row in cursor:
                    print(" | ".join(str(value) for value in row))
            else:
                print("Statement executed on disposable database.")
        except sqlite3.Error as exc:
            print("SQLite:", exc)
finally:
    db.close()
