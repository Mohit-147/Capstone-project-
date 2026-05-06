@echo off
REM SVSU Chatbot Backend Startup Script for Windows

echo.
echo ====================================
echo SVSU Chatbot Backend Startup
echo ====================================
echo.

cd chatbot-backend

echo Checking Python...
python --version

echo.
echo Starting Flask server on http://localhost:5000
echo Press Ctrl+C to stop the server
echo.

python main.py

pause
