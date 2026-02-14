@echo off
if not exist venv (
    echo Virtual environment not found. Please run install.bat first.
    pause
    exit /b
)

echo Activating virtual environment...
call venv\Scripts\activate

echo Initializing database...
venv\Scripts\python setup_db.py

echo Starting application...
venv\Scripts\python app.py
pause
