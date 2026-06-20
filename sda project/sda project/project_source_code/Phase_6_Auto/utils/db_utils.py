"""
db_utils.py - Database Helpers for Test Verification
======================================================
Purpose:
    Direct database queries to verify test outcomes (gold source).
    Useful for confirming that UI actions actually persisted data.

Guideline:
    - Used for State Validation oracles.
    - Never commit/rollback in tests — only read to verify.
"""

import sqlite3
from config.settings import DB_PATH


class DBVerifier:
    """
    Read-only database verifier for test assertions.

    Usage:
        db = DBVerifier()
        count = db.count("user", "role='patient'")
        user = db.find_one("user", "username='admin'")
    """

    def __init__(self, db_path=None):
        self.db_path = db_path or DB_PATH

    def _connect(self):
        """Create a new connection (avoid sharing across threads)."""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def count(self, table, where_clause):
        """
        Count rows matching a condition.

        Oracle Type: State Validation
        Why: Verifies data was created/updated/deleted as expected.
        """
        conn = self._connect()
        try:
            cur = conn.execute(
                f"SELECT COUNT(*) as cnt FROM {table} WHERE {where_clause}"
            )
            row = cur.fetchone()
            return row["cnt"] if row else 0
        finally:
            conn.close()

    def find_one(self, table, where_clause):
        """
        Fetch single row matching condition.

        Oracle Type: Expected Value Comparison
        Returns: dict or None.
        """
        conn = self._connect()
        try:
            cur = conn.execute(
                f"SELECT * FROM {table} WHERE {where_clause} LIMIT 1"
            )
            row = cur.fetchone()
            return dict(row) if row else None
        finally:
            conn.close()

    def find_all(self, table, where_clause=""):
        """
        Fetch all rows matching condition.

        Oracle Type: Expected Value Comparison
        Returns: list of dicts.
        """
        conn = self._connect()
        try:
            query = f"SELECT * FROM {table}"
            if where_clause:
                query += f" WHERE {where_clause}"
            cur = conn.execute(query)
            return [dict(row) for row in cur.fetchall()]
        finally:
            conn.close()

    def exists(self, table, where_clause):
        """
        Check if a row exists.

        Oracle Type: State Validation
        Returns: bool.
        """
        return self.count(table, where_clause) > 0

    def table_has_rows(self, table):
        """
        Verify a table is not empty.

        Oracle Type: Invariant
        Why: Core tables should never be empty after seeding.
        """
        conn = self._connect()
        try:
            cur = conn.execute(f"SELECT COUNT(*) as cnt FROM {table}")
            row = cur.fetchone()
            return row["cnt"] > 0
        finally:
            conn.close()

    def column_values(self, table, column, where_clause=""):
        """
        Fetch all values of a specific column.

        Oracle Type: Expected Value Comparison
        Returns: list.
        """
        conn = self._connect()
        try:
            query = f"SELECT {column} FROM {table}"
            if where_clause:
                query += f" WHERE {where_clause}"
            cur = conn.execute(query)
            return [row[column] for row in cur.fetchall()]
        finally:
            conn.close()
