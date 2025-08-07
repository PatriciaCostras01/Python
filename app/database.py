import sqlite3
import json
import os

DB_PATH = "math_requests.db"


def init_db():
    if not os.path.exists(DB_PATH):
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS requests (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    operation TEXT NOT NULL,
                    input TEXT NOT NULL,
                    result TEXT NOT NULL,
                    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
                )
            """)
            conn.commit()


def log_request(operation: str, input_data: dict, result: any):
    init_db()  # Te asiguri că e creată
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO requests (operation, input, result)
            VALUES (?, ?, ?)
        """, (operation, json.dumps(input_data), str(result)))
        conn.commit()
