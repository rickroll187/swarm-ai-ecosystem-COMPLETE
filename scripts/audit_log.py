"""Encrypted audit logging."""
import sqlite3
import json
from datetime import datetime, timezone
from cryptography.fernet import Fernet
from pathlib import Path

class AuditLogger:
    def __init__(self, db_path: str = "logs/audit.db"):
        self.db_path = db_path
        self.key = Fernet.generate_key()
        self.cipher = Fernet(self.key)
        self._init_db()
    
    def _init_db(self):
        Path(self.db_path).parent.mkdir(parents=True, exist_ok=True)
        conn = sqlite3.connect(self.db_path)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS audit_log (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT NOT NULL,
                event_type TEXT NOT NULL,
                encrypted_data BLOB NOT NULL
            )
        """)
        conn.commit()
        conn.close()
    
    def log_event(self, event_type: str, data: dict):
        encrypted = self.cipher.encrypt(json.dumps(data).encode())
        conn = sqlite3.connect(self.db_path)
        conn.execute(
            "INSERT INTO audit_log (timestamp, event_type, encrypted_data) VALUES (?, ?, ?)",
            (datetime.now(timezone.utc).isoformat(), event_type, encrypted)
        )
        conn.commit()
        conn.close()
