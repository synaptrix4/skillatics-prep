@echo off
echo ========================================
echo Starting Skillatics Application
echo ========================================
echo.

echo Starting Backend Server...
start "Skillatics Backend" cmd /k "cd backend && python app.py"

timeout /t 3 /nobreak > nul

echo Starting Frontend Server...
start "Skillatics Frontend" cmd /k "cd frontend && npm start"

echo.
echo ========================================
echo Servers are starting...
echo ========================================
echo Backend: http://localhost:5000
echo Frontend: http://localhost:3000
echo.
echo Two terminal windows will open:
echo 1. Backend Server (Flask)
echo 2. Frontend Server (React)
echo.
echo Login with test credentials:
echo Student: student@test.com / password123
echo Admin: admin@test.com / admin123
echo TPO: tpo@test.com / tpo123
echo.
echo ========================================
echo Press any key to close this window...
pause > nul


