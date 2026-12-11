"""SQLite connection management, short transactions, and repeatable migrations."""

import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path

MIGRATIONS = Path(__file__).parent / "migrations"


class Database:
    """Thin SQLite wrapper enforcing one short transaction per unit of work."""

    def __init__(self, path: str):
        self.path = path
        Path(path).parent.mkdir(parents=True, exist_ok=True)

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.path, timeout=10, isolation_level=None)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        conn.execute("PRAGMA busy_timeout = 10000")
        return conn

    @contextmanager
    def session(self, write: bool = False) -> Iterator[sqlite3.Connection]:
        """Open one transaction; commit on success or roll back on any exception."""
        conn = self._connect()
        try:
            # IMMEDIATE acquires the write lock upfront to avoid writer deadlocks.
            conn.execute("BEGIN IMMEDIATE" if write else "BEGIN")
            yield conn
            conn.execute("COMMIT")
        except BaseException:
            if conn.in_transaction:
                conn.execute("ROLLBACK")
            raise
        finally:
            conn.close()

    def migrate(self) -> list[str]:
        """Apply any unrecorded .sql migrations in filename order."""
        conn = self._connect()
        applied: list[str] = []
        try:
            conn.execute("PRAGMA journal_mode = WAL")
            conn.execute("CREATE TABLE IF NOT EXISTS schema_version (name TEXT PRIMARY KEY)")
            done = {row["name"] for row in conn.execute("SELECT name FROM schema_version")}
            for script in sorted(MIGRATIONS.glob("*.sql")):
                if script.name in done:
                    continue
                conn.executescript(
                    f"BEGIN;\n{script.read_text(encoding='utf-8')}\n"
                    f"INSERT INTO schema_version VALUES ('{script.name}');\nCOMMIT;"
                )
                applied.append(script.name)
            return applied
        finally:
            conn.close()
