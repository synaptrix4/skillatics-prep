#!/usr/bin/env python3
"""
Complete Skillatics Setup for MongoDB Atlas
This script sets up Skillatics to use your existing MongoDB Atlas database
"""

import os
import sys
import subprocess
import time
from pathlib import Path

def print_banner():
    """Print the Skillatics Atlas setup banner"""
    print("""
    ╔══════════════════════════════════════════════════════════════╗
    ║                                                              ║
    ║  🎓 SKILLATICS - MONGODB ATLAS SETUP                        ║
    ║                                                              ║
    ║  This script will:                                           ║
    ║  • Configure your MongoDB Atlas connection                   ║
    ║  • Create 3 user roles (Student, Admin, TPO)                ║
    ║  • Add comprehensive sample data                             ║
    ║  • Set up the complete learning system                       ║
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

def setup_atlas_connection():
    """Set up MongoDB Atlas connection"""
    print("\n🔗 Setting up MongoDB Atlas Connection...")
    
    # Check if .env file exists
    env_file = Path("backend/.env")
    if env_file.exists():
        print("✅ Found existing .env file")
    else:
        print("📝 Creating .env file...")
        # Copy from template
        with open("backend/atlas_config.txt", "r") as template:
            content = template.read()
        with open("backend/.env", "w") as env:
            env.write(content)
        print("✅ Created .env file from template")
    
    print("\n📋 IMPORTANT: Update your .env file with your Atlas connection string!")
    print("   File: backend/.env")
    print("   Update: MONGO_URI=mongodb+srv://username:password@cluster.mongodb.net/skillaticsDB")
    print("\n   Make sure to:")
    print("   • Replace 'username' with your Atlas username")
    print("   • Replace 'password' with your Atlas password")
    print("   • Replace 'cluster' with your cluster name")
    print("   • Ensure your IP is whitelisted in Atlas")
    
    input("\nPress Enter when you've updated the .env file...")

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

def setup_atlas_database():
    """Set up the Atlas database with data"""
    print("\n🗄️ Setting up Atlas Database...")
    
    try:
        # Run the Atlas database setup script
        result = subprocess.run(
            ["python", "setup_atlas_database.py"],
            cwd="backend",
            capture_output=True,
            text=True,
            timeout=60
        )
        
        if result.returncode == 0:
            print("✅ Atlas database setup completed successfully!")
            print("📊 Created in your Atlas database:")
            print("   • 3 user roles (Student, Admin, TPO)")
            print("   • 20+ comprehensive questions across 5 topics")
            print("   • 8 sample quiz results with realistic performance")
            print("   • System notifications and achievements")
            print("   • Optimized database indexes")
            return True
        else:
            print(f"❌ Atlas database setup failed: {result.stderr}")
            return False
    except Exception as e:
        print(f"❌ Atlas database setup failed: {e}")
        return False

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
    """Print the success message"""
    print("\n" + "="*60)
    print("🎉 SKILLATICS WITH ATLAS IS NOW RUNNING!")
    print("="*60)
    print()
    print("🌐 Access URLs:")
    print("   Frontend: http://localhost:3000")
    print("   Backend:  http://localhost:5000")
    print()
    print("👥 User Accounts (Created in your Atlas database):")
    print("   📚 Student: student@skillatics.com / password123")
    print("   ⚙️  Admin:   admin@skillatics.com / admin123")
    print("   🏫 TPO:     tpo@skillatics.com / tpo123")
    print()
    print("🎯 Features Available:")
    print("   • Adaptive quizzes with AI-powered difficulty")
    print("   • Real-time proctoring with webcam monitoring")
    print("   • Advanced analytics and performance tracking")
    print("   • Code editor with execution environment")
    print("   • Gamification with points and leaderboards")
    print("   • Data export and system health monitoring")
    print()
    print("🧪 Test the system:")
    print("   python test_all_features.py")
    print()
    print("📊 All data is stored in your MongoDB Atlas database!")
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
    
    # Setup Atlas connection
    setup_atlas_connection()
    
    # Install dependencies
    if not install_dependencies():
        print("❌ Failed to install dependencies")
        return False
    
    # Setup Atlas database
    if not setup_atlas_database():
        print("❌ Failed to setup Atlas database")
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
        print("\n\n👋 Goodbye! Thanks for using Skillatics with Atlas!")
        sys.exit(0)

