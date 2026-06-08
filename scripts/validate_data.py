import sqlite3
from pathlib import Path
from config_loader import CONFIG

ROOT = Path(__file__).resolve().parent.parent

db_name = CONFIG["database"]["name"]

conn = sqlite3.connect(ROOT / db_name)

count = conn.execute(
    "SELECT COUNT(*) FROM customers"
).fetchone()[0]

if count == 0:
    raise Exception("Validation Failed : No Data Found")

# if count < 10:
#     raise Exception(
#         f"Validation Failed : Expected 10 rows, found {count}"
#     )

print(f"Validation Passed : {count} rows found")