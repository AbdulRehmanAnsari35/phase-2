@echo off
echo Starting Todo Frontend Server...
echo.

REM Change to the frontend directory
cd /d "%~dp0"

REM Install dependencies if not already installed
echo Installing frontend dependencies...
npm install
if errorlevel 1 (
    echo Failed to install dependencies
    pause
    exit /b 1
)
echo Dependencies installed successfully
echo.

REM Start the frontend server
echo Starting frontend server on port 3000...
echo Visit http://localhost:3000 to access the application
echo.
npm run dev

pause