"""Two edit windows, one row. Run with Python 3.9+."""
from contextlib import closing
from pathlib import Path
import sqlite3
import tempfile

SCHEMA = """
CREATE TABLE ticket(id INTEGER PRIMARY KEY, note TEXT NOT NULL,
                    rev INTEGER NOT NULL DEFAULT 0);
INSERT INTO ticket(id, note) VALUES (7, 'Inspect');
"""
READ = "SELECT note, rev FROM ticket WHERE id = ?"
WRITE = "UPDATE ticket SET note = ?, rev = rev + 1 WHERE id = ?"
GUARDED = WRITE + " AND rev = ?"


def exercise(path, guarded):
    # Autocommit each statement. Nobody holds a transaction while typing.
    with closing(sqlite3.connect(path, isolation_level=None)) as first, \
         closing(sqlite3.connect(path, isolation_level=None)) as second:
        first.executescript(SCHEMA)
        original = first.execute(READ, (7,)).fetchone()
        draft = second.execute(READ, (7,)).fetchone()
        assert original == draft == ("Inspect", 0)
        assert first.execute(GUARDED, ("Replace belt", 7, original[1])).rowcount == 1
        if guarded:
            saved = second.execute(GUARDED, ("Call owner", 7, draft[1]))
        else:
            saved = second.execute(WRITE, ("Call owner", 7))
        current = second.execute(READ, (7,)).fetchone()
        print("guarded" if guarded else "id only", "| changed", saved.rowcount, "|", current)
        if not guarded:
            assert (saved.rowcount, current) == (1, ("Call owner", 2))
            return
        assert (saved.rowcount, current) == (0, ("Replace belt", 1))
        # Simulate the person reviewing both notes and choosing a combined text.
        merged = "Replace belt. Call owner."
        assert second.execute(GUARDED, (merged, 7, current[1])).rowcount == 1
        assert first.execute(READ, (7,)).fetchone() == (merged, 2)
        first.execute("DELETE FROM ticket WHERE id = ?", (7,))
        assert second.execute(GUARDED, ("Close", 7, 2)).rowcount == 0
        assert second.execute(READ, (7,)).fetchone() is None
        print("reviewed edit saved at rev 2 | deleted row detected")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as temp:
        for mode in (False, True):
            exercise(Path(temp) / f"{mode}.db", mode)
