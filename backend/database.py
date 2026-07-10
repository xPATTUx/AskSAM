import sqlite3
from datetime import datetime
from typing import Optional, List, Tuple

DB_PATH = 'audit_log.db'

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS audit_log (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ticket_id INTEGER,
            timestamp TEXT,
            action TEXT,
            details TEXT
        )
    ''')
    conn.commit()
    conn.close()

def log_action(ticket_id: int, action: str, details: Optional[str] = None):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''
        INSERT INTO audit_log (ticket_id, timestamp, action, details)
        VALUES (?, ?, ?, ?)
    ''', (ticket_id, datetime.utcnow().isoformat(), action, details))
    conn.commit()
    conn.close()

def fetch_logs(limit: int = 100) -> List[Tuple]:
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''
        SELECT ticket_id, timestamp, action, details FROM audit_log
        ORDER BY timestamp DESC
        LIMIT ?
    ''', (limit,))
    rows = c.fetchall()
    conn.close()
    return rows

# Initialize DB on import
init_db() 