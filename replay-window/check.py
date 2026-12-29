"""Demonstrate the gap between saving a business change and acknowledging it."""
import sqlite3
from contextlib import closing
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase, main


class LostReply(Exception):
    pass


def adjust(path, key, units, *, atomic=True, lose_reply=False):
    """One synthetic stock item. The stored receipt carries the original result."""
    with closing(sqlite3.connect(path, isolation_level=None)) as db:
        db.execute('BEGIN IMMEDIATE')
        try:
            receipt = db.execute('SELECT units, balance FROM receipt WHERE id=?',
                                 (key,)).fetchone()
            if receipt:
                if receipt[0] != units:
                    raise ValueError('same key, different adjustment')
                db.commit()
                return receipt[1]
            db.execute('UPDATE stock SET balance=balance+?', (units,))
            balance = db.execute('SELECT balance FROM stock').fetchone()[0]
            if not atomic:
                db.commit()  # Deliberately broken: the receipt is still missing.
                if lose_reply:
                    raise LostReply
                db.execute('BEGIN IMMEDIATE')
            db.execute('INSERT INTO receipt VALUES (?, ?, ?)', (key, units, balance))
            db.commit()
        except BaseException:
            db.rollback()
            raise
        if lose_reply:
            raise LostReply  # Arithmetic and receipt are already durable together.
        return balance


class TestRetry(TestCase):
    def test_reopen(self):
        for atomic, expected in [(False, 14), (True, 12)]:
            with self.subTest(atomic=atomic), TemporaryDirectory() as folder:
                path = Path(folder) / 'stock.db'
                with closing(sqlite3.connect(path)) as db:
                    db.executescript('''
                        CREATE TABLE stock (balance INTEGER NOT NULL);
                        INSERT INTO stock VALUES (10);
                        CREATE TABLE receipt (id TEXT PRIMARY KEY NOT NULL,
                            units INTEGER NOT NULL, balance INTEGER NOT NULL);
                    ''')
                with self.assertRaises(LostReply):
                    adjust(path, 'A', 2, atomic=atomic, lose_reply=True)
                with closing(sqlite3.connect(path)) as db:
                    self.assertEqual(db.execute('SELECT balance FROM stock').fetchone(), (12,))
                    self.assertEqual(db.execute('SELECT count(*) FROM receipt').fetchone(),
                                     (int(atomic),))
                self.assertEqual(adjust(path, 'A', 2, atomic=atomic), expected)
                print('one commit' if atomic else 'split commits',
                      '| start 10 | first write 12 | after retry', expected)
                if atomic:
                    self.assertEqual(adjust(path, 'B', -1), 11)
                    self.assertEqual(adjust(path, 'A', 2), 12)
                    with self.assertRaisesRegex(ValueError, 'different adjustment'):
                        adjust(path, 'A', 9)
                    with closing(sqlite3.connect(path)) as db:
                        self.assertEqual(db.execute('SELECT balance FROM stock').fetchone(), (11,))
                        self.assertEqual(db.execute('SELECT count(*) FROM receipt').fetchone(), (2,))
                    print('replay A returned 12 | conflicting A refused | stock 11 | receipts 2')


if __name__ == '__main__':
    main()
