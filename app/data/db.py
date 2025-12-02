import sqlite3
from pathlib import Path

# Path to the database file (inside DATA folder)
DB_PATH = Path("DATA") / "intelligence_platform.db"

def get_connection():
    """
    Create a connection to the SQLite database.
    If the database file does not exist, it will be created automatically.
    """
    return sqlite3.connect(DB_PATH)
