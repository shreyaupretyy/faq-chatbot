@echo off
REM Quick start script for FAQ Chatbot
REM This script starts both backend and frontend servers

echo ========================================
echo FAQ Chatbot - Quick Start
echo ========================================
echo.

REM Check if .env file exists
if not exist .env (
    echo ERROR: .env file not found!
    echo Please copy .env.example to .env and add your OpenAI API key
    echo.
    pause
    exit /b 1
)

echo Starting FAQ Chatbot servers...
echo.
echo Backend will run on: http://localhost:8000
echo Frontend will run on: http://localhost:8501
echo.
echo Press Ctrl+C in each window to stop the servers
echo.
pause

REM Start backend in new window
start "FAQ Chatbot - Backend" cmd /k "venv\Scripts\activate && cd backend && python main.py"

REM Wait a moment for backend to start
timeout /t 3 /nobreak > nul

REM Start frontend in new window
start "FAQ Chatbot - Frontend" cmd /k "venv\Scripts\activate && cd frontend && streamlit run app.py"

echo.
echo Both servers are starting in separate windows...
echo Check the new command windows for status
echo.
