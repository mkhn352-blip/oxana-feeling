import sqlite3
from pathlib import Path

DB = Path(__file__).with_name("oxana_memory.db")

def remember(text):
    with sqlite3.connect(DB) as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS memories (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                content TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        db.execute(
            "INSERT INTO memories (content) VALUES (?)",
            (text,)
        )

def recall(limit=20):
    with sqlite3.connect(DB) as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS memories (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                content TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        return db.execute(
            "SELECT content FROM memories ORDER BY id DESC LIMIT ?",
            (limit,)
        ).fetchall()

if __name__ == "__main__":
    remember("من OXANA هستم؛ دستیار فارسی‌زبان")
    print("OXANA MEMORY READY")
    for item in recall():
        print("-", item[0])
