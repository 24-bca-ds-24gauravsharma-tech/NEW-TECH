@echo off
echo ============================================
echo     SEC-PRO Portfolio Website
echo ============================================
echo.

REM Check Python installation
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    pause
    exit /b 1
)

echo [1/3] Starting Backend Server...
echo.

REM Start backend in background
cd backend
start "SEC-PRO Backend" cmd /k "python app.py"
timeout /t 3 /nobreak >nul

echo [2/3] Starting Frontend Server...
echo.

REM Start frontend
cd..
start "SEC-PRO Frontend" cmd /k "python -m http.server 8000"
timeout /t 2 /nobreak >nul

echo [3/3] Opening Portfolio...
echo.

REM Open browser
timeout /t 3 /nobreak >nul
start http://localhost:8000

echo.
echo ============================================
echo   SEC-PRO Portfolio is now running!
echo ============================================
echo.
echo Frontend: http://localhost:8000
echo Admin Panel: http://localhost:8000/admin.html
echo Backend API: http://localhost:5000
echo.
echo Admin Credentials: admin / admin123
echo.
echo Press any key to exit...
pause >nul