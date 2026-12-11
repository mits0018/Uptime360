
import sqlite3
import os

# Project paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
DB_PATH = os.path.join(DATA_DIR, "monitoring.db")


def create_database():

    # Create data folder if it does not exist
    os.makedirs(DATA_DIR, exist_ok=True)

    # Connect to SQLite database
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Create monitoring table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS website_checks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            website_name TEXT,
            url TEXT,
            status_code INTEGER,
            response_time REAL,
            is_success INTEGER,
            error_message TEXT,
            checked_at TEXT
        )
    """)

    conn.commit()
    conn.close()

    print("Database created successfully!")


if __name__ == "__main__":
    create_database()
