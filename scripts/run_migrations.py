import sqlite3
from config_loader import CONFIG
from pathlib import Path

db_name = CONFIG["database"]["name"]

ROOT = Path(__file__).resolve().parent.parent

db_path = ROOT / db_name
migrations_path = ROOT / "migrations"

conn = sqlite3.connect(db_path)

# Tracking table
conn.execute("""
CREATE TABLE IF NOT EXISTS migration_history (
    filename TEXT PRIMARY KEY
)
""")

# Sab migration files uthao
migration_files = sorted(
    migrations_path.glob("*.sql")
)

for migration_file in migration_files:

    filename = migration_file.name

    # Check pehle chal chuki hai ya nahi
    result = conn.execute(
        """
        SELECT filename
        FROM migration_history
        WHERE filename = ?
        """,
        (filename,)
    ).fetchone()

    if result:
        print(f"SKIPPED : {filename}")
        continue

    print(f"RUNNING : {filename}")

    sql = migration_file.read_text()

    conn.executescript(sql)

    conn.execute(
        """
        INSERT INTO migration_history(filename)
        VALUES(?)
        """,
        (filename,)
    )

    conn.commit()

    print(f"DONE : {filename}")

print("All migrations completed")