@echo off
REM Face Age Detection - Run Script
REM This script checks dependencies and runs the application

echo.
echo ================================
echo Face Age Detection Application
echo ================================
echo.

REM Check if Python is installed
echo Checking for Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo.
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python and add it to your PATH
    pause
    exit /b 1
)
for /f "tokens=*" %%i in ('python --version') do set PYTHON_VERSION=%%i
echo OK - Python found: %PYTHON_VERSION%

REM Check if virtual environment exists
echo.
if not exist ".venv" (
    echo Creating virtual environment...
    python -m venv .venv
    echo OK - Virtual environment created
) else (
    echo OK - Virtual environment already exists
)

REM Activate virtual environment
echo.
echo Activating virtual environment...
call .venv\Scripts\activate.bat
echo OK - Virtual environment activated

REM Install dependencies
echo.
echo Installing dependencies from requirements.txt...
pip install -r requirements.txt
if errorlevel 1 (
    echo.
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)
echo OK - Dependencies installed successfully

REM Run the application
echo.
echo Starting Face Age Detection Application...
echo Press 'q' to exit the application
echo.

python face_age_detection.py

echo.
echo Application closed
pause
