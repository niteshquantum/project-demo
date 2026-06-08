from logger_config import logger
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

print("=" * 50)
print("PIPELINE STARTED")
logger.info("PIPELINE STARTED")
print("=" * 50)

# Stage 1
print("\n[STAGE 1] RUN MIGRATIONS")

subprocess.run(
    ["python", str(ROOT / "scripts" / "run_migrations.py")],
    check=True
)
logger.info("MIGRATIONS COMPLETED")

# Stage 2
print("\n[STAGE 2] LOAD DATA")

subprocess.run(
    ["python", str(ROOT / "scripts" / "load_data.py")],
    check=True
)
logger.info("DATA LOADED")

#stage 3
print("\n[STAGE 3] VALIDATION")

subprocess.run(
    ["python", str(ROOT / "scripts" / "validate_data.py")],
    check=True
)

logger.info("VALIDATION PASSED")

# Stage 4
print("\n[STAGE 4] REPORT")

subprocess.run(
    ["python", str(ROOT / "scripts" / "report.py")],
    check=True
)
logger.info("REPORT GENERATED")

print("\n" + "=" * 50) 
print("PIPELINE SUCCESS")
logger.info("PIPELINE SUCCESS")
print("=" * 50)