@echo off
echo Checking for Python...
py --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Python Launcher (py) is not installed.
    echo Please install Python from https://www.python.org/downloads/
    pause
    exit /b
)

echo Creating virtual environment...
if not exist venv (
    py -m venv venv
)

echo Activating virtual environment...
call venv\Scripts\activate

echo Installing dependencies...
venv\Scripts\python -m pip install -r requirements.txt

echo Setup complete!
pause
