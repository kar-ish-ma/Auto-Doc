import sqlite3
import json

class Storage:
    def __init__(self, db="papers.db"):
        self.conn = sqlite3.connect(db, check_same_thread=False)
        self._init()

    def _init(self):
        c = self.conn.cursor()
        c.execute("""
            CREATE TABLE IF NOT EXISTS papers (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                filename TEXT,
                raw_text TEXT,
                summary TEXT,
                meta JSON
            )
        """)
        self.conn.commit()

    def save_paper(self, filename, raw_text, summary, meta=None):
        c = self.conn.cursor()
        c.execute(
            "INSERT INTO papers (filename, raw_text, summary, meta) VALUES (?, ?, ?, ?)",
            (filename, raw_text, summary, json.dumps(meta or {}))
        )
        self.conn.commit()
        return c.lastrowid
