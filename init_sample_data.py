"""
Initialize Skillatics Database with Sample Data
This script adds sample questions and test users to your MongoDB database.
Run this after setting up your database connection.
"""

import os
import sys
from datetime import datetime
from pymongo import MongoClient
from flask_bcrypt import Bcrypt
from dotenv import load_dotenv

# Load environment variables
load_dotenv('backend/.env')

# Get MongoDB URI
mongo_uri = os.getenv("MONGO_URI")
if not mongo_uri:
    print("❌ MONGO_URI not found in .env file")
    print("Please set your MongoDB connection string in backend/.env")
    sys.exit(1)

# Initialize Bcrypt
bcrypt = Bcrypt()

# Connect to MongoDB
try:
    client = MongoClient(mongo_uri)
    db = client["skillaticsDB"]
    print("✅ Connected to MongoDB successfully")
except Exception as e:
    print(f"❌ Error connecting to MongoDB: {e}")
    sys.exit(1)

# Sample Questions
sample_questions = [
    {
        "questionText": "What is 2 + 2?",
        "options": ["3", "4", "5", "6"],
        "correctAnswerIndex": 1,
        "topic": "Mathematics",
        "difficulty": 1
    },
    {
        "questionText": "Which programming language is known for web development?",
        "options": ["Python", "JavaScript", "C++", "Java"],
        "correctAnswerIndex": 1,
        "topic": "Programming",
        "difficulty": 1
    },
    {
        "questionText": "What is the capital of France?",
        "options": ["London", "Berlin", "Paris", "Madrid"],
        "correctAnswerIndex": 2,
        "topic": "General",
        "difficulty": 1
    },
    {
        "questionText": "What is the time complexity of binary search?",
        "options": ["O(n)", "O(log n)", "O(n^2)", "O(1)"],
        "correctAnswerIndex": 1,
        "topic": "Programming",
        "difficulty": 2
    },
    {
        "questionText": "Which data structure uses LIFO?",
        "options": ["Queue", "Stack", "Array", "Tree"],
        "correctAnswerIndex": 1,
        "topic": "Programming",
        "difficulty": 2
    },
    {
        "questionText": "What is the derivative of x^2?",
        "options": ["x", "2x", "x^2", "2"],
        "correctAnswerIndex": 1,
        "topic": "Mathematics",
        "difficulty": 2
    },
    {
        "questionText": "Which sorting algorithm has O(n log n) average time complexity?",
        "options": ["Bubble Sort", "Merge Sort", "Selection Sort", "Insertion Sort"],
        "correctAnswerIndex": 1,
        "topic": "Programming",
        "difficulty": 3
    },
    {
        "questionText": "What is the integral of 1/x?",
        "options": ["x^2", "ln(x)", "e^x", "1/x^2"],
        "correctAnswerIndex": 1,
        "topic": "Mathematics",
        "difficulty": 3
    },
    {
        "questionText": "In Python, what does 'self' represent?",
        "options": ["A global variable", "The instance of the class", "A function", "A module"],
        "correctAnswerIndex": 1,
        "topic": "Programming",
        "difficulty": 2
    },
    {
        "questionText": "What is the speed of light?",
        "options": ["300,000 km/s", "150,000 km/s", "450,000 km/s", "600,000 km/s"],
        "correctAnswerIndex": 0,
        "topic": "Science",
        "difficulty": 2
    },
    {
        "questionText": "Which planet is known as the Red Planet?",
        "options": ["Venus", "Mars", "Jupiter", "Saturn"],
        "correctAnswerIndex": 1,
        "topic": "Science",
        "difficulty": 1
    },
    {
        "questionText": "What is the largest ocean on Earth?",
        "options": ["Atlantic", "Indian", "Arctic", "Pacific"],
        "correctAnswerIndex": 3,
        "topic": "General",
        "difficulty": 1
    },
    {
        "questionText": "If a train travels 120 km in 2 hours, what is its average speed?",
        "options": ["50 km/h", "60 km/h", "70 km/h", "80 km/h"],
        "correctAnswerIndex": 1,
        "topic": "Aptitude",
        "difficulty": 1
    },
    {
        "questionText": "What is 15% of 200?",
        "options": ["20", "25", "30", "35"],
        "correctAnswerIndex": 2,
        "topic": "Aptitude",
        "difficulty": 1
    },
    {
        "questionText": "Which of the following is a NoSQL database?",
        "options": ["MySQL", "PostgreSQL", "MongoDB", "Oracle"],
        "correctAnswerIndex": 2,
        "topic": "Programming",
        "difficulty": 2
    }
]

# Sample Users
sample_users = [
    {
        "email": "student@test.com",
        "password": "password123",
        "role": "student",
        "points": 0
    },
    {
        "email": "admin@test.com",
        "password": "admin123",
        "role": "admin",
        "points": 0
    },
    {
        "email": "tpo@test.com",
        "password": "tpo123",
        "role": "tpo",
        "points": 0
    }
]

def init_questions():
    """Initialize sample questions"""
    try:
        # Check if questions already exist
        existing_count = db.questions.count_documents({})
        
        if existing_count > 0:
            print(f"ℹ️  Database already has {existing_count} questions")
            response = input("Do you want to add more sample questions? (y/n): ")
            if response.lower() != 'y':
                return
        
        # Insert sample questions
        result = db.questions.insert_many(sample_questions)
        print(f"✅ Added {len(result.inserted_ids)} sample questions")
        
    except Exception as e:
        print(f"❌ Error adding questions: {e}")

def init_users():
    """Initialize sample users"""
    try:
        added_users = []
        
        for user_data in sample_users:
            # Check if user already exists
            existing_user = db.users.find_one({"email": user_data["email"]})
            
            if existing_user:
                print(f"ℹ️  User {user_data['email']} already exists")
                continue
            
            # Hash password
            hashed_password = bcrypt.generate_password_hash(user_data["password"]).decode('utf-8')
            
            # Insert user
            user_doc = {
                "email": user_data["email"],
                "password": hashed_password,
                "role": user_data["role"],
                "points": user_data["points"]
            }
            
            db.users.insert_one(user_doc)
            added_users.append(user_data["email"])
            print(f"✅ Created user: {user_data['email']} (password: {user_data['password']}) - Role: {user_data['role']}")
        
        if not added_users:
            print("ℹ️  All sample users already exist")
        
    except Exception as e:
        print(f"❌ Error adding users: {e}")

def show_summary():
    """Show database summary"""
    try:
        questions_count = db.questions.count_documents({})
        users_count = db.users.count_documents({})
        results_count = db.results.count_documents({})
        
        print("\n" + "="*50)
        print("DATABASE SUMMARY")
        print("="*50)
        print(f"Total Questions: {questions_count}")
        print(f"Total Users: {users_count}")
        print(f"Total Quiz Results: {results_count}")
        print("="*50)
        
        print("\n📝 TEST CREDENTIALS:")
        print("-" * 50)
        print("Student Account:")
        print("  Email: student@test.com")
        print("  Password: password123")
        print()
        print("Admin Account:")
        print("  Email: admin@test.com")
        print("  Password: admin123")
        print()
        print("TPO Account:")
        print("  Email: tpo@test.com")
        print("  Password: tpo123")
        print("-" * 50)
        
    except Exception as e:
        print(f"❌ Error getting summary: {e}")

if __name__ == "__main__":
    print("\n" + "="*50)
    print("SKILLATICS DATABASE INITIALIZATION")
    print("="*50 + "\n")
    
    # Initialize questions
    print("📚 Initializing Questions...")
    init_questions()
    
    print("\n👥 Initializing Users...")
    init_users()
    
    # Show summary
    show_summary()
    
    print("\n✅ Database initialization complete!")
    print("🚀 You can now start the backend and frontend servers")
    print("\nBackend: cd backend && python app.py")
    print("Frontend: cd frontend && npm start")
