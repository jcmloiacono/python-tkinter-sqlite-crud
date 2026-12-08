"""Local SQLite storage for the educational CRUD example."""

import sqlite3
from contextlib import closing
from pathlib import Path


class RecordStore:
    def __init__(self, path='records.sqlite3'):
        self.path = Path(path)
        with closing(sqlite3.connect(self.path)) as conn, conn:
            conn.execute('''CREATE TABLE IF NOT EXISTS records (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                first_name TEXT NOT NULL,
                last_name TEXT NOT NULL DEFAULT '',
                address TEXT NOT NULL DEFAULT '',
                comments TEXT NOT NULL DEFAULT ''
            )''')

    def create(self, first_name, last_name='', address='', comments=''):
        first_name = self._validate_name(first_name)
        with closing(sqlite3.connect(self.path)) as conn, conn:
            result = conn.execute(
                'INSERT INTO records (first_name, last_name, address, comments) VALUES (?, ?, ?, ?)',
                (first_name, last_name, address, comments),
            )
            return result.lastrowid

    def read(self, record_id):
        with closing(sqlite3.connect(self.path)) as conn:
            return conn.execute(
                'SELECT id, first_name, last_name, address, comments FROM records WHERE id = ?',
                (record_id,),
            ).fetchone()

    def update(self, record_id, first_name, last_name='', address='', comments=''):
        first_name = self._validate_name(first_name)
        with closing(sqlite3.connect(self.path)) as conn, conn:
            result = conn.execute(
                'UPDATE records SET first_name = ?, last_name = ?, address = ?, comments = ? WHERE id = ?',
                (first_name, last_name, address, comments, record_id),
            )
            return result.rowcount > 0

    def delete(self, record_id):
        with closing(sqlite3.connect(self.path)) as conn, conn:
            result = conn.execute('DELETE FROM records WHERE id = ?', (record_id,))
            return result.rowcount > 0

    @staticmethod
    def _validate_name(first_name):
        first_name = first_name.strip()
        if not first_name:
            raise ValueError('El nombre es obligatorio.')
        return first_name
