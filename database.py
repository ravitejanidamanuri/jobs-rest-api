import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "jobs.db"


def get_connection() -> sqlite3.Connection:
    """Open a connection to the SQLite database with dict-like row access."""
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    """Create the jobs table if it does not already exist."""
    with get_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS jobs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                company TEXT NOT NULL,
                location TEXT NOT NULL,
                salary INTEGER,
                job_type TEXT NOT NULL,
                description TEXT NOT NULL
            )
            """
        )
        conn.commit()


def get_db():
    """FastAPI dependency that yields a database connection and closes it after the request."""
    conn = get_connection()
    try:
        yield conn
    finally:
        conn.close()
