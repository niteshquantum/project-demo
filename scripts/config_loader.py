import yaml
from pathlib import Path
from dotenv import load_dotenv
import os

ROOT = Path(__file__).resolve().parent.parent

load_dotenv(ROOT / ".env")

env = os.getenv("APP_ENV", "DEV").lower()

config_file = ROOT / "config" / f"app-{env}.yaml"

with open(config_file) as f:
    CONFIG = yaml.safe_load(f)