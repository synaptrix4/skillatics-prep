@echo off
echo ========================================
echo Skillatics - Initialization and Startup
echo ========================================
echo.

echo Step 1: Initializing database with sample data...
echo.
python init_sample_data.py

echo.
echo ========================================
echo Database initialized!
echo ========================================
echo.
echo Now starting the servers...
echo.
echo Please open TWO separate terminals:
echo.
echo Terminal 1 - Backend:
echo   cd backend
echo   python app.py
echo.
echo Terminal 2 - Frontend:
echo   cd frontend
echo   npm start
echo.
echo Or simply run: start_servers.bat
echo.
pause
