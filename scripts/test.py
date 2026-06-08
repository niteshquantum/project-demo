import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

conn = sqlite3.connect(ROOT / "demo.db")

rows = conn.execute(
    "PRAGMA table_info(orders)"
).fetchall()

for row in rows:
    print(row)