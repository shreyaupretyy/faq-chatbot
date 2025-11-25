# FAQ Chatbot - Quick Start Script for PowerShell

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "FAQ Chatbot - Quick Start" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check if .env file exists
if (-not (Test-Path .env)) {
    Write-Host "ERROR: .env file not found!" -ForegroundColor Red
    Write-Host "Please copy .env.example to .env and add your OpenAI API key" -ForegroundColor Yellow
    Write-Host ""
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host "Starting FAQ Chatbot servers..." -ForegroundColor Green
Write-Host ""
Write-Host "Backend will run on: http://localhost:8000" -ForegroundColor Yellow
Write-Host "Frontend will run on: http://localhost:8501" -ForegroundColor Yellow
Write-Host ""
Write-Host "Press Ctrl+C in each window to stop the servers" -ForegroundColor Gray
Write-Host ""
Read-Host "Press Enter to start"

# Start backend in new window
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$PWD'; venv\Scripts\Activate.ps1; cd backend; python main.py"

# Wait for backend to start
Write-Host "Starting backend..." -ForegroundColor Yellow
Start-Sleep -Seconds 3

# Start frontend in new window
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$PWD'; venv\Scripts\Activate.ps1; cd frontend; streamlit run app.py"

Write-Host ""
Write-Host "Both servers are starting in separate windows..." -ForegroundColor Green
Write-Host "Check the new PowerShell windows for status" -ForegroundColor Gray
Write-Host ""
