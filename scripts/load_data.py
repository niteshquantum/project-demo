import sqlite3
import pandas as pd
from pathlib import Path
from config_loader import CONFIG

ROOT = Path(__file__).resolve().parent.parent

db_name = CONFIG["database"]["name"]

csv_file = ROOT / "data" / CONFIG["files"]["customer_csv"]

conn = sqlite3.connect(ROOT / db_name)

df = pd.read_csv(csv_file)

df.to_sql(
    "customers",
    conn,
    if_exists="replace",
    index=False
)

print("Data Loaded")