
import sqlite3
from pathlib import Path
from contextlib import closing
from datetime import datetime

# __file__ represents the location of this Python script
# .parent obtains the directory containing the script
# The / operator joins the directory with the database filename
# Obtain the root directory of the project
ROOT_DIR = Path(__file__).resolve().parent.parent

# Locate the database inside the data directory
DB_PATH = ROOT_DIR / "Data" / "database.db"

def initialize_database():
    # Connect to the database
    # If the database file does not exist, SQLite creates it
    # conn is the variable representing the database connection
    # closing() ensures that the connection is closed afterward
    with closing(sqlite3.connect(DB_PATH)) as conn:
        # Start a transaction context, changes ar commited if
        # successful or rolled back if an exception occurs
        with conn:
            # execute() sends an SQL command to the database
            conn.execute("""
                CREATE TABLE IF NOT EXISTS confirmations (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    confirmed INTEGER NOT NULL,
                    date TEXT NOT NULL,
                    time TEXT NOT NULL
                )
            """)

def save_confirmation(name):
    # Obtain the current local date and time
    now = datetime.now()
    # Connect to the existing database
    with closing(sqlite3.connect(DB_PATH)) as conn:
        # Automatically commit successful database changes
        with conn:
            # INSERT INTO adds a new row to the specified table
            # The question marks are placeholders for Python values
            # Using placeholders safely handles user-provided text
            conn.execute("""
                INSERT INTO confirmations
                (name, confirmed, date, time)
                VALUES (?, ?, ?, ?)
            """, (
                name,                         # User's name
                1,                            # Confirmation status
                now.strftime("%Y-%m-%d"),     # Year-month-day
                now.strftime("%H:%M:%S")      # Hour-minute-second
            ))
