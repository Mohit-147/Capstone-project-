#!/bin/bash
# SVSU Chatbot Backend Startup Script for Mac/Linux

echo "===================================="
echo "SVSU Chatbot Backend Startup"
echo "===================================="
echo ""

cd chatbot-backend

echo "Checking Python..."
python3 --version

echo ""
echo "Starting Flask server on http://localhost:5000"
echo "Press Ctrl+C to stop the server"
echo ""

python3 main.py
