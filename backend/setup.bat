@echo off
REM Setup script for Python backend (Windows)

echo Setting up MyChart Data Export Tool - Backend

REM Create virtual environment
echo Creating virtual environment...
python -m venv venv

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Upgrade pip
echo Upgrading pip...
pip install --upgrade pip

REM Install dependencies
echo Installing dependencies...
pip install -r requirements.txt

echo.
echo Setup complete!
echo.
echo To activate the virtual environment, run:
echo   venv\Scripts\activate
echo.
echo To run the server, run:
echo   python app.py
echo.
echo Don't forget to create a .env file with your Epic API credentials!

pause

