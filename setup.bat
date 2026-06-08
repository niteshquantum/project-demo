@echo off

echo =====================================
echo Creating Virtual Environment
echo =====================================

python -m venv venv

call venv\Scripts\activate

echo =====================================
echo Installing Requirements
echo =====================================

pip install -r requirements.txt

echo =====================================
echo Running Pipeline
echo =====================================

python scripts\run_pipeline.py

pause