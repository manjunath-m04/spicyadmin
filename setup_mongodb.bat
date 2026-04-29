@echo off
REM MongoDB Restaurant API Setup Script for Windows

echo.
echo ================================
echo MongoDB Migration Setup Script
echo ================================
echo.

cd /d "g:\fsdproject\attachments"

echo [1/5] Installing dependencies from requirements.txt...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    exit /b 1
)
echo [OK] Dependencies installed

echo.
echo [2/5] Running Django migrations...
python manage.py migrate auth --run-syncdb
if errorlevel 1 (
    echo ERROR: Migrations failed
    exit /b 1
)
echo [OK] Migrations completed

echo.
echo [3/5] Creating superuser (optional)...
echo Skip this if user already exists
python manage.py createsuperuser
echo [OK] Superuser created (or skipped)

echo.
echo [4/5] Seeding MongoDB with 44 menu items...
python manage.py seed_mongo
if errorlevel 1 (
    echo ERROR: Seeding failed
    exit /b 1
)
echo [OK] Menu items seeded

echo.
echo ================================
echo Setup Complete!
echo ================================
echo.
echo NEXT STEPS:
echo 1. Make sure MongoDB is running:
echo    mongod --dbpath "C:\data\db"
echo.
echo 2. Start the Django server in another terminal:
echo    python manage.py runserver 0.0.0.0:8000
echo.
echo 3. Access API at: http://localhost:8000/api/menu/
echo.
pause
