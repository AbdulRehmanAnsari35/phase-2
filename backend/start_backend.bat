@echo off
echo Starting Todo Backend Server...
echo.

REM Change to the backend directory
cd /d "%~dp0"

REM Activate the virtual environment
call venv\Scripts\activate

REM Check if activation was successful
if errorlevel 1 (
    echo Failed to activate virtual environment
    pause
    exit /b 1
)

echo Virtual environment activated
echo.

REM Create database tables if they don't exist
echo Creating database tables...
python create_db.py
if errorlevel 1 (
    echo Failed to create database tables
    pause
    exit /b 1
)
echo Database tables created successfully
echo.

REM Start the backend server
echo Starting backend server on port 8000...
echo Visit http://localhost:8000/docs for API documentation
echo.
uvicorn app.main:app --reload --port 8000

pause