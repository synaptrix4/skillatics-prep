#!/usr/bin/env python3
"""
Comprehensive setup and start script for Skillatics
This script will:
1. Set up the database with sample data
2. Create default users (student, admin, TPO)
3. Start both backend and frontend servers
"""

import os
import sys
import subprocess
import time
import signal
import threading
from pathlib import Path

def run_command(command, cwd=None, shell=True):
    """Run a command and return the result"""
    try:
        result = subprocess.run(
            command, 
            cwd=cwd, 
            shell=shell, 
            capture_output=True, 
            text=True,
            check=True
        )
        return result.stdout, result.stderr
    except subprocess.CalledProcessError as e:
        print(f"Error running command: {command}")
        print(f"Error: {e.stderr}")
        return None, e.stderr

def check_requirements():
    """Check if all requirements are installed"""
    print("Checking requirements...")
    
    # Check Python
    try:
        python_version = subprocess.run(["python", "--version"], capture_output=True, text=True)
        print(f"✓ Python: {python_version.stdout.strip()}")
    except:
        print("✗ Python not found")
        return False
    
    # Check Node.js
    try:
        node_version = subprocess.run(["node", "--version"], capture_output=True, text=True)
        print(f"✓ Node.js: {node_version.stdout.strip()}")
    except:
        print("✗ Node.js not found")
        return False
    
    # Check npm
    try:
        npm_version = subprocess.run(["npm", "--version"], capture_output=True, text=True)
        print(f"✓ npm: {npm_version.stdout.strip()}")
    except:
        print("✗ npm not found")
        return False
    
    return True

def setup_backend():
    """Set up the backend"""
    print("\n" + "="*50)
    print("Setting up Backend...")
    print("="*50)
    
    backend_dir = Path("backend")
    if not backend_dir.exists():
        print("✗ Backend directory not found")
        return False
    
    # Install Python dependencies
    print("Installing Python dependencies...")
    stdout, stderr = run_command("pip install -r requirements.txt", cwd=backend_dir)
    if stderr and "error" in stderr.lower():
        print(f"Warning: {stderr}")
    
    # Set up database
    print("Setting up database...")
    stdout, stderr = run_command("python setup_database.py", cwd=backend_dir)
    if stderr and "error" in stderr.lower():
        print(f"Database setup warning: {stderr}")
    else:
        print("✓ Database setup completed")
    
    return True

def setup_frontend():
    """Set up the frontend"""
    print("\n" + "="*50)
    print("Setting up Frontend...")
    print("="*50)
    
    frontend_dir = Path("frontend")
    if not frontend_dir.exists():
        print("✗ Frontend directory not found")
        return False
    
    # Install Node.js dependencies
    print("Installing Node.js dependencies...")
    stdout, stderr = run_command("npm install", cwd=frontend_dir)
    if stderr and "error" in stderr.lower():
        print(f"Warning: {stderr}")
    else:
        print("✓ Frontend dependencies installed")
    
    return True

def start_servers():
    """Start both backend and frontend servers"""
    print("\n" + "="*50)
    print("Starting Servers...")
    print("="*50)
    
    processes = []
    
    try:
        # Start backend server
        print("Starting backend server on port 5000...")
        backend_process = subprocess.Popen(
            ["python", "app.py"],
            cwd="backend",
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        processes.append(("Backend", backend_process))
        
        # Wait a moment for backend to start
        time.sleep(3)
        
        # Start frontend server
        print("Starting frontend server on port 3000...")
        frontend_process = subprocess.Popen(
            ["npm", "start"],
            cwd="frontend",
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        processes.append(("Frontend", frontend_process))
        
        print("\n" + "="*50)
        print("🚀 SERVERS STARTED SUCCESSFULLY!")
        print("="*50)
        print("📱 Frontend: http://localhost:3000")
        print("🔧 Backend: http://localhost:5000")
        print("\n👥 Default Users:")
        print("   Student: student@skillatics.com / password123")
        print("   Admin: admin@skillatics.com / admin123")
        print("   TPO: tpo@skillatics.com / tpo123")
        print("\nPress Ctrl+C to stop all servers")
        print("="*50)
        
        # Monitor processes
        while True:
            time.sleep(1)
            for name, process in processes:
                if process.poll() is not None:
                    print(f"❌ {name} server stopped unexpectedly")
                    return False
    
    except KeyboardInterrupt:
        print("\n\n🛑 Stopping servers...")
        for name, process in processes:
            print(f"Stopping {name}...")
            process.terminate()
            try:
                process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                process.kill()
        print("✓ All servers stopped")
        return True
    
    except Exception as e:
        print(f"Error starting servers: {e}")
        return False

def main():
    """Main function"""
    print("🎓 Skillatics Setup and Start Script")
    print("="*50)
    
    # Check if we're in the right directory
    if not Path("backend").exists() or not Path("frontend").exists():
        print("❌ Please run this script from the project root directory")
        print("   Make sure you have 'backend' and 'frontend' folders")
        return False
    
    # Check requirements
    if not check_requirements():
        print("❌ Missing requirements. Please install Python, Node.js, and npm")
        return False
    
    # Setup backend
    if not setup_backend():
        print("❌ Backend setup failed")
        return False
    
    # Setup frontend
    if not setup_frontend():
        print("❌ Frontend setup failed")
        return False
    
    # Start servers
    if not start_servers():
        print("❌ Failed to start servers")
        return False
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)

