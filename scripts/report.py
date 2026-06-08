import sqlite3
from pathlib import Path
from config_loader import CONFIG
db_name = CONFIG["database"]["name"]
report_name = CONFIG["reports"]["report_file"]

ROOT = Path(__file__).resolve().parent.parent

conn = sqlite3.connect(ROOT / db_name)

count = conn.execute(
    "select count(*) from customers"
).fetchone()[0]

report_dir = ROOT / "reports"
report_dir.mkdir(exist_ok=True)

report_file = report_dir / report_name

with open(report_file, "w") as f:
    f.write("ETL SUMMARY REPORT\n")
    f.write("=" * 30 + "\n")
    f.write(f"Customer Count : {count}\n")

print(f"Total Rows = {count}")
print("Report Generated")