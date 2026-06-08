@echo off

python -m venv venv

call venv\Scripts\activate

pip install -r requirements.txt

python scripts\load_data.py

python scripts\report.py

pause