import sqlite3
from datetime import datetime

DB_PATH = "sentiments.db"

def get_connection():
    return sqlite3.connect(DB_PATH)

def init_db():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS sentiments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT NOT NULL,
            sentiment TEXT NOT NULL,
            score REAL NOT NULL,
            created_at TEXT NOT NULL
        )
        """
    )
    conn.commit()
    conn.close()

def save_sentiment(text: str, sentiment: str, score: float):
    conn = get_connection()
    cur = conn.cursor()
    created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    # dùng parameterized query để tránh SQL injection
    cur.execute(
        "INSERT INTO sentiments (text, sentiment, score, created_at) VALUES (?, ?, ?, ?)",
        (text, sentiment, score, created_at),
    )
    conn.commit()
    conn.close()

def get_recent(limit: int = 50):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT text, sentiment, score, created_at "
        "FROM sentiments ORDER BY created_at DESC LIMIT ?",
        (limit,),
    )
    rows = cur.fetchall()
    conn.close()
    return rows
