@echo off
REM Ensure UTF-8 support in the terminal
chcp 65001 >nul

REM Path to your Python script
set SCRIPT_PATH=C:\shorts\create.py

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Python is not installed or not added to PATH.
    pause
    exit /b 1
)

REM Run the Python script with all arguments
python "%SCRIPT_PATH%" %*
if errorlevel 1 (
    echo An error occurred while running the Python script.
    pause
)