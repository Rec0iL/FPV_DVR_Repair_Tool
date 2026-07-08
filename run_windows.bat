@echo off
setlocal

echo =========================================
echo       FPV DVR Repair GUI Launcher
echo =========================================
echo.

:: Check if Python is installed
where python >nul 2>nul
if %errorlevel% neq 0 (
    echo [ERROR] Python is not installed or not in your system PATH!
    echo.
    echo Please download and install Python from the official website:
    echo https://www.python.org/downloads/
    echo.
    echo IMPORTANT: During the installation process, make sure to check 
    echo the box that says "Add python.exe to PATH" at the bottom!
    echo.
    pause
    exit /b 1
)

echo [OK] Python is installed.
echo.

:: Check if pip is available
where pip >nul 2>nul
if %errorlevel% neq 0 (
    echo [ERROR] pip is not installed. Please reinstall Python and make sure pip is included.
    pause
    exit /b 1
)

echo Checking and installing required dependencies...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo [ERROR] Failed to install dependencies. Please check your internet connection.
    pause
    exit /b 1
)

echo.
echo Launching the GUI...
python repair_gui.py

if %errorlevel% neq 0 (
    echo.
    echo [ERROR] The application crashed or encountered an error.
    pause
)

endlocal
