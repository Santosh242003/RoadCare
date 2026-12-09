@echo off
TITLE RoadCare - Portals Launcher
echo ======================================================================
echo   AI-BASED ROAD DAMAGE DETECTION AND REPORTING SYSTEM (ROADCARE)
echo   Starting Three Independent Portals in Separate Windows...
echo ======================================================================
echo.

cd /d "%~dp0"

echo [1/3] Starting Citizen User Portal on Port 5001...
start "RoadCare - Citizen User Portal (Port 5001)" cmd /k "python run_user.py"

timeout /t 2 /nobreak >nul

echo [2/3] Starting Municipal Authority Admin Portal on Port 5002...
start "RoadCare - Municipal Admin Portal (Port 5002)" cmd /k "python run_admin.py"

timeout /t 2 /nobreak >nul

echo [3/3] Starting Roadways Department Operations Portal on Port 5003...
start "RoadCare - Roadways Department Portal (Port 5003)" cmd /k "python run_agency.py"

echo.
echo ======================================================================
echo   ALL THREE PORTALS ARE NOW RUNNING:
echo.
echo   1. Citizen User Portal:        http://127.0.0.1:5001
echo   2. Municipal Admin Portal:     http://127.0.0.1:5002 (admin / admin123)
echo   3. Roadways Department Portal: http://127.0.0.1:5003 (roadways / roadways123)
echo.
echo   Close any individual window or press Ctrl+C inside it to stop a portal.
echo ======================================================================
pause
