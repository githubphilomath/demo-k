@echo off
echo ==========================================
echo    CANTEEN MANAGEMENT SYSTEM PROTOTYPE
echo ==========================================
echo.

echo [1/2] Starting Backend Server (Port 8000)...
start "Canteen Backend" python backend/server.py
timeout /t 2 /nobreak >nul

echo [2/2] Starting Frontend Server (Port 8080)...
rem Python can also serve static files for frontend easily
start "Canteen Frontend" python -m http.server 8080 --directory frontend

echo.
echo All systems go!
echo Backend is running on http://localhost:8000
echo Frontend is hosted at http://localhost:8080
echo.
echo Opening Frontend in Browser...
start http://localhost:8080

pause
