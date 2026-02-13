@echo off
REM Windows batch script to run AI Data Analyst Agent

setlocal enabledelayedexpansion

cd /d "%~dp0ai_data_analyst_agent"

REM Check if venv exists
if not exist "venv\" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Install dependencies
pip install -r requirements.txt

REM Run Streamlit app
echo Starting AI Data Analyst Agent...
streamlit run ui/streamlit_app.py

pause
