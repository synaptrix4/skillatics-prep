#!/bin/bash

echo "Starting Skillatics MVP..."

echo ""
echo "Starting Backend Server..."
gnome-terminal -- bash -c "cd backend && source venv/bin/activate && python app.py; exec bash"

echo ""
echo "Starting Frontend Server..."
gnome-terminal -- bash -c "cd frontend && npm start; exec bash"

echo ""
echo "Both servers are starting..."
echo "Backend: http://localhost:5000"
echo "Frontend: http://localhost:3000"


