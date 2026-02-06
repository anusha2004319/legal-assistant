@echo off
REM Legal Assistant Launcher for Windows
REM This script sets up and launches the Legal Assistant

setlocal enabledelayedexpansion

echo.
echo ============================================================
echo Legal Assistant - AI-Powered Contract Analysis Tool
echo ============================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python 3.9+ from python.org
    pause
    exit /b 1
)

REM Check if .env file exists
if not exist ".env" (
    echo.
    echo IMPORTANT: .env file not found!
    echo.
    echo Please create .env file with your API key:
    echo.
    echo    ANTHROPIC_API_KEY=your_api_key_here
    echo.
    echo Get your API key from: https://console.anthropic.com
    echo.
    echo After creating .env, run this script again.
    pause
    exit /b 1
)

REM Check if Streamlit is available
streamlit --version >nul 2>&1
if %errorlevel% neq 0 (
    echo.
    echo Installing Streamlit and dependencies...
    python -m pip install --user streamlit spacy nltk pdfplumber python-docx anthropic python-dotenv
    
    if %errorlevel% neq 0 (
        echo Error: Failed to install dependencies
        pause
        exit /b 1
    )
)

REM Launch the application
echo.
echo Starting Legal Assistant...
echo Opening browser at http://localhost:8501
echo.

streamlit run app.py

REM If Streamlit exit, show message
if %errorlevel% equ 0 (
    echo.
    echo Legal Assistant closed normally.
) else (
    echo.
    echo Error occurred. Check the messages above.
)

pause
