#!/usr/bin/env python3
"""
Complete Skillatics Startup Script
This script will set up and start the entire Skillatics system
"""

import os
import sys
import subprocess
import time
import signal
import threading
from pathlib import Path

def print_banner():
    """Print the Skillatics banner"""
    print("""
    ╔══════════════════════════════════════════════════════════════╗
    ║                                                              ║
    ║  🎓 SKILLATICS - COMPREHENSIVE LEARNING MANAGEMENT SYSTEM   ║
    ║                                                              ║
    ║  Features:                                                   ║
    ║  • Adaptive Quizzes with AI-powered difficulty             ║
    ║  • Real-time Proctoring with Webcam Monitoring             ║
    ║  • Advanced Analytics & Performance Tracking               ║
    ║  • Role-based Access (Student, TPO, Admin)                 ║
    ║  • Code Editor with Execution Environment                  ║
    ║  • Gamification with Leaderboards & Points                 ║
    ║  • Data Export & Reporting                                  ║
    ║                                                              ║
    ╚══════════════════════════════════════════════════════════════╝
    """)

def check_requirements():
    """Check system requirements"""
    print("🔍 Checking System Requirements...")
    
    requirements = {
        "Python": ["python", "--version"],
        "Node.js": ["node", "--version"],
        "npm": ["npm", "--version"]
    }
    
    missing = []
    for name, command in requirements.items():
        try:
            result = subprocess.run(command, capture_output=True, text=True, timeout=5)
            if result.returncode == 0:
                print(f"✅ {name}: {result.stdout.strip()}")
            else:
                missing.append(name)
        except:
            missing.append(name)
    
    if missing:
        print(f"\n❌ Missing requirements: {', '.join(missing)}")
        print("Please install the missing requirements and try again.")
        return False
    
    print("✅ All requirements satisfied!")
    return True

def setup_database():
    """Set up the database with sample data"""
    print("\n🗄️ Setting up Database...")
    
    try:
        # Run the database setup script
        result = subprocess.run(
            ["python", "setup_database.py"],
            cwd="backend",
            capture_output=True,
            text=True,
            timeout=30
        )
        
        if result.returncode == 0:
            print("✅ Database setup completed successfully!")
            print("📊 Sample data created:")
            print("   • 15+ quiz questions across multiple topics")
            print("   • 3 default user accounts")
            print("   • Sample quiz results")
            print("   • System notifications")
            return True
        else:
            print(f"⚠️ Database setup warning: {result.stderr}")
            return True  # Continue even with warnings
    except Exception as e:
        print(f"❌ Database setup failed: {e}")
        return False

def install_dependencies():
    """Install all dependencies"""
    print("\n📦 Installing Dependencies...")
    
    # Backend dependencies
    print("Installing Python dependencies...")
    try:
        result = subprocess.run(
            ["pip", "install", "-r", "requirements.txt"],
            cwd="backend",
            capture_output=True,
            text=True,
            timeout=60
        )
        if result.returncode == 0:
            print("✅ Backend dependencies installed")
        else:
            print(f"⚠️ Backend dependencies warning: {result.stderr}")
    except Exception as e:
        print(f"❌ Backend dependencies failed: {e}")
        return False
    
    # Frontend dependencies
    print("Installing Node.js dependencies...")
    try:
        result = subprocess.run(
            ["npm", "install"],
            cwd="frontend",
            capture_output=True,
            text=True,
            timeout=120
        )
        if result.returncode == 0:
            print("✅ Frontend dependencies installed")
        else:
            print(f"⚠️ Frontend dependencies warning: {result.stderr}")
    except Exception as e:
        print(f"❌ Frontend dependencies failed: {e}")
        return False
    
    return True

def start_servers():
    """Start both backend and frontend servers"""
    print("\n🚀 Starting Servers...")
    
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
        
        # Wait for backend to start
        print("Waiting for backend to initialize...")
        time.sleep(5)
        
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
        
        # Wait for frontend to start
        print("Waiting for frontend to initialize...")
        time.sleep(10)
        
        print_success_message()
        
        # Monitor processes
        monitor_processes(processes)
        
    except KeyboardInterrupt:
        print("\n\n🛑 Shutting down servers...")
        stop_processes(processes)
    except Exception as e:
        print(f"❌ Error starting servers: {e}")
        stop_processes(processes)
        return False

def print_success_message():
    """Print the success message with all information"""
    print("\n" + "="*60)
    print("🎉 SKILLATICS IS NOW RUNNING!")
    print("="*60)
    print()
    print("🌐 Access URLs:")
    print("   Frontend: http://localhost:3000")
    print("   Backend:  http://localhost:5000")
    print()
    print("👥 Default User Accounts:")
    print("   📚 Student: student@skillatics.com / password123")
    print("   ⚙️  Admin:   admin@skillatics.com / admin123")
    print("   🏫 TPO:     tpo@skillatics.com / tpo123")
    print()
    print("🎯 Features to Test:")
    print("   • Take adaptive quizzes with proctoring")
    print("   • View performance analytics and leaderboards")
    print("   • Manage questions (Admin)")
    print("   • Export data and view institution analytics (TPO)")
    print("   • Monitor system health (Admin)")
    print("   • Use the code editor for programming practice")
    print()
    print("🧪 Run Tests:")
    print("   python test_all_features.py")
    print()
    print("📖 Documentation:")
    print("   See COMPLETE_SETUP_GUIDE.md for detailed instructions")
    print()
    print("Press Ctrl+C to stop all servers")
    print("="*60)

def monitor_processes(processes):
    """Monitor running processes"""
    while True:
        time.sleep(1)
        for name, process in processes:
            if process.poll() is not None:
                print(f"❌ {name} server stopped unexpectedly")
                return False

def stop_processes(processes):
    """Stop all running processes"""
    for name, process in processes:
        print(f"Stopping {name}...")
        process.terminate()
        try:
            process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            process.kill()

def main():
    """Main function"""
    print_banner()
    
    # Check if we're in the right directory
    if not Path("backend").exists() or not Path("frontend").exists():
        print("❌ Please run this script from the project root directory")
        print("   Make sure you have 'backend' and 'frontend' folders")
        return False
    
    # Check requirements
    if not check_requirements():
        return False
    
    # Install dependencies
    if not install_dependencies():
        print("❌ Failed to install dependencies")
        return False
    
    # Setup database
    if not setup_database():
        print("❌ Failed to setup database")
        return False
    
    # Start servers
    if not start_servers():
        print("❌ Failed to start servers")
        return False
    
    return True

if __name__ == "__main__":
    try:
        success = main()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye! Thanks for using Skillatics!")
        sys.exit(0)

