import sqlite3
import hashlib
from datetime import datetime, timedelta

DB_PATH = "radar.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS seen_news (
            hash TEXT PRIMARY KEY,
            title TEXT,
            source TEXT,
            sent_at TEXT
        )
    """)
    conn.commit()
    conn.close()

def make_hash(text: str) -> str:
    return hashlib.md5(text.lower().strip().encode()).hexdigest()

def is_seen(title: str) -> bool:
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    h = make_hash(title)
    c.execute("SELECT 1 FROM seen_news WHERE hash = ?", (h,))
    result = c.fetchone()
    conn.close()
    return result is not None

def mark_seen(title: str, source: str):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    h = make_hash(title)
    c.execute(
        "INSERT OR IGNORE INTO seen_news (hash, title, source, sent_at) VALUES (?, ?, ?, ?)",
        (h, title, source, datetime.now().isoformat())
    )
    conn.commit()
    conn.close()

def cleanup_old(days=3):
    """3 günden eski kayıtları sil"""
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    cutoff = (datetime.now() - timedelta(days=days)).isoformat()
    c.execute("DELETE FROM seen_news WHERE sent_at < ?", (cutoff,))
    conn.commit()
    conn.close()
