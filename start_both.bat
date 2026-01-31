@echo off
echo Starting Todo Application (Backend and Frontend)...
echo.

REM Start backend server in a new window
start "Todo Backend Server" cmd /k "cd /d F:\todo_frontend_phase\backend && venv\Scripts\activate && uvicorn app.main:app --reload --port 8000"

REM Wait a moment for the backend to start
timeout /t 3 /nobreak >nul

REM Start frontend server in a new window
start "Todo Frontend Server" cmd /k "cd /d F:\todo_frontend_phase\frontend && npm run dev"

echo Both servers are starting...
echo Backend: http://localhost:8000 (with docs at http://localhost:8000/docs)
echo Frontend: http://localhost:3000
echo.
echo Two command windows should appear, one for each server.
echo Close this window when you want to shut down the servers.

pause