#!/usr/bin/env python3
"""
MongoDB Atlas setup script for Skillatics
This script initializes the Atlas database with sample data and creates the 3 user roles
"""

import os
import sys
from datetime import datetime, timedelta
from pymongo import MongoClient
from bson import ObjectId
import bcrypt
import random

# Add the current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Load environment variables from .env file
from dotenv import load_dotenv
load_dotenv()

# MongoDB Atlas connection
MONGO_URI = os.getenv("MONGO_URI")
if not MONGO_URI:
    print("❌ MONGO_URI environment variable is required")
    print("Please set your MongoDB Atlas connection string in the .env file")
    print("Example: MONGO_URI=mongodb+srv://username:password@cluster.mongodb.net/skillaticsDB")
    sys.exit(1)

def hash_password(password):
    """Hash a password using bcrypt"""
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

def create_atlas_connection():
    """Create connection to MongoDB Atlas"""
    try:
        client = MongoClient(MONGO_URI)
        # Test the connection
        client.admin.command('ping')
        print("✅ Connected to MongoDB Atlas successfully")
        return client
    except Exception as e:
        print(f"❌ Failed to connect to MongoDB Atlas: {e}")
        print("Please check your connection string and network access settings")
        return None

def create_user_roles(client):
    """Create the 3 user roles in Atlas database"""
    print("👥 Creating user roles...")
    
    db = client.skillaticsDB
    
    # Clear existing users
    db.users.delete_many({})
    print("🗑️ Cleared existing users")
    
    # Create the 3 user roles
    users = [
        {
            "email": "student@skillatics.com",
            "password": hash_password("password123"),
            "role": "student",
            "points": 0,
            "created_at": datetime.utcnow(),
            "profile": {
                "name": "Student User",
                "institution": "Skillatics University",
                "department": "Computer Science"
            }
        },
        {
            "email": "admin@skillatics.com", 
            "password": hash_password("admin123"),
            "role": "admin",
            "points": 0,
            "created_at": datetime.utcnow(),
            "profile": {
                "name": "Admin User",
                "institution": "Skillatics University",
                "department": "Administration"
            }
        },
        {
            "email": "tpo@skillatics.com",
            "password": hash_password("tpo123"),
            "role": "tpo", 
            "points": 0,
            "created_at": datetime.utcnow(),
            "profile": {
                "name": "TPO User",
                "institution": "Skillatics University",
                "department": "Training & Placement"
            }
        }
    ]
    
    result = db.users.insert_many(users)
    print(f"✅ Created {len(result.inserted_ids)} user roles")
    
    # Create indexes for better performance
    db.users.create_index("email", unique=True)
    db.users.create_index("role")
    print("✅ Created database indexes")
    
    return result.inserted_ids

def create_sample_questions(client):
    """Create comprehensive sample questions for Atlas database"""
    print("📚 Creating sample questions...")
    
    db = client.skillaticsDB
    
    # Clear existing questions
    db.questions.delete_many({})
    print("🗑️ Cleared existing questions")
    
    # Comprehensive question set
    questions = [
        # Aptitude Questions
        {
            "questionText": "What is the next number in the sequence: 2, 4, 8, 16, ?",
            "options": ["24", "32", "28", "20"],
            "correctAnswerIndex": 1,
            "topic": "Aptitude",
            "difficulty": 1,
            "time_limit": 60,
            "explanation": "Each number is multiplied by 2"
        },
        {
            "questionText": "If a train travels 120 km in 2 hours, what is its speed?",
            "options": ["60 km/h", "40 km/h", "80 km/h", "100 km/h"],
            "correctAnswerIndex": 0,
            "topic": "Aptitude", 
            "difficulty": 1,
            "time_limit": 60,
            "explanation": "Speed = Distance / Time = 120/2 = 60 km/h"
        },
        {
            "questionText": "What is 25% of 200?",
            "options": ["40", "50", "60", "80"],
            "correctAnswerIndex": 1,
            "topic": "Aptitude",
            "difficulty": 1,
            "time_limit": 60,
            "explanation": "25% of 200 = 0.25 × 200 = 50"
        },
        {
            "questionText": "If 5 workers can complete a job in 10 days, how many days will 10 workers take?",
            "options": ["5 days", "10 days", "15 days", "20 days"],
            "correctAnswerIndex": 0,
            "topic": "Aptitude",
            "difficulty": 2,
            "time_limit": 90,
            "explanation": "More workers = less time. 10 workers = 5 days"
        },
        {
            "questionText": "A clock shows 3:15. What is the angle between the hour and minute hands?",
            "options": ["0°", "7.5°", "15°", "30°"],
            "correctAnswerIndex": 1,
            "topic": "Aptitude",
            "difficulty": 3,
            "time_limit": 120,
            "explanation": "At 3:15, minute hand is at 3, hour hand is 1/4 way from 3 to 4"
        },
        
        # Mathematics Questions
        {
            "questionText": "What is the value of x in the equation: 2x + 5 = 15?",
            "options": ["5", "10", "7.5", "3"],
            "correctAnswerIndex": 0,
            "topic": "Mathematics",
            "difficulty": 2,
            "time_limit": 90,
            "explanation": "2x = 15 - 5 = 10, so x = 5"
        },
        {
            "questionText": "Which of the following is a prime number?",
            "options": ["15", "17", "21", "25"],
            "correctAnswerIndex": 1,
            "topic": "Mathematics",
            "difficulty": 1,
            "time_limit": 60,
            "explanation": "17 is only divisible by 1 and itself"
        },
        {
            "questionText": "What is the area of a circle with radius 7 cm?",
            "options": ["154 cm²", "44 cm²", "49 cm²", "22 cm²"],
            "correctAnswerIndex": 0,
            "topic": "Mathematics",
            "difficulty": 2,
            "time_limit": 90,
            "explanation": "Area = πr² = π × 7² = 49π ≈ 154 cm²"
        },
        {
            "questionText": "What is the derivative of x³?",
            "options": ["3x²", "x²", "3x", "x³/3"],
            "correctAnswerIndex": 0,
            "topic": "Mathematics",
            "difficulty": 3,
            "time_limit": 120,
            "explanation": "d/dx(x³) = 3x² using power rule"
        },
        
        # Programming Questions
        {
            "questionText": "What does HTML stand for?",
            "options": ["HyperText Markup Language", "High Tech Modern Language", "Home Tool Markup Language", "Hyperlink and Text Markup Language"],
            "correctAnswerIndex": 0,
            "topic": "Programming",
            "difficulty": 1,
            "time_limit": 60,
            "explanation": "HTML is HyperText Markup Language"
        },
        {
            "questionText": "Which programming language is known for its use in data science?",
            "options": ["Java", "Python", "C++", "JavaScript"],
            "correctAnswerIndex": 1,
            "topic": "Programming",
            "difficulty": 1,
            "time_limit": 60,
            "explanation": "Python is widely used in data science and machine learning"
        },
        {
            "questionText": "What is the time complexity of binary search?",
            "options": ["O(n)", "O(log n)", "O(n²)", "O(1)"],
            "correctAnswerIndex": 1,
            "topic": "Programming",
            "difficulty": 3,
            "time_limit": 120,
            "explanation": "Binary search eliminates half the search space each iteration"
        },
        {
            "questionText": "Which of the following is NOT a programming paradigm?",
            "options": ["Object-Oriented", "Functional", "Procedural", "Algorithmic"],
            "correctAnswerIndex": 3,
            "topic": "Programming",
            "difficulty": 2,
            "time_limit": 90,
            "explanation": "Algorithmic is not a programming paradigm"
        },
        
        # Science Questions
        {
            "questionText": "What is the chemical symbol for Gold?",
            "options": ["Go", "Gd", "Au", "Ag"],
            "correctAnswerIndex": 2,
            "topic": "Science",
            "difficulty": 1,
            "time_limit": 60,
            "explanation": "Au comes from the Latin word 'aurum'"
        },
        {
            "questionText": "What is the speed of light in vacuum?",
            "options": ["3 × 10⁸ m/s", "3 × 10⁶ m/s", "3 × 10⁹ m/s", "3 × 10⁷ m/s"],
            "correctAnswerIndex": 0,
            "topic": "Science",
            "difficulty": 2,
            "time_limit": 90,
            "explanation": "Speed of light is approximately 3 × 10⁸ m/s"
        },
        {
            "questionText": "Which planet is known as the Red Planet?",
            "options": ["Venus", "Mars", "Jupiter", "Saturn"],
            "correctAnswerIndex": 1,
            "topic": "Science",
            "difficulty": 1,
            "time_limit": 60,
            "explanation": "Mars appears red due to iron oxide on its surface"
        },
        {
            "questionText": "What is the atomic number of Carbon?",
            "options": ["6", "12", "14", "16"],
            "correctAnswerIndex": 0,
            "topic": "Science",
            "difficulty": 2,
            "time_limit": 90,
            "explanation": "Carbon has 6 protons, so its atomic number is 6"
        },
        
        # General Knowledge Questions
        {
            "questionText": "What is the capital of Australia?",
            "options": ["Sydney", "Melbourne", "Canberra", "Perth"],
            "correctAnswerIndex": 2,
            "topic": "General",
            "difficulty": 1,
            "time_limit": 60,
            "explanation": "Canberra is the capital city of Australia"
        },
        {
            "questionText": "Who wrote 'Romeo and Juliet'?",
            "options": ["Charles Dickens", "William Shakespeare", "Jane Austen", "Mark Twain"],
            "correctAnswerIndex": 1,
            "topic": "General",
            "difficulty": 1,
            "time_limit": 60,
            "explanation": "William Shakespeare wrote Romeo and Juliet"
        },
        {
            "questionText": "Which ocean is the largest?",
            "options": ["Atlantic", "Pacific", "Indian", "Arctic"],
            "correctAnswerIndex": 1,
            "topic": "General",
            "difficulty": 1,
            "time_limit": 60,
            "explanation": "The Pacific Ocean is the largest ocean on Earth"
        },
        {
            "questionText": "What is the currency of Japan?",
            "options": ["Won", "Yuan", "Yen", "Dong"],
            "correctAnswerIndex": 2,
            "topic": "General",
            "difficulty": 1,
            "time_limit": 60,
            "explanation": "The Japanese currency is called Yen"
        }
    ]
    
    result = db.questions.insert_many(questions)
    print(f"✅ Created {len(result.inserted_ids)} sample questions")
    
    # Create indexes for better performance
    db.questions.create_index("topic")
    db.questions.create_index("difficulty")
    db.questions.create_index([("topic", 1), ("difficulty", 1)])
    print("✅ Created question indexes")
    
    return result.inserted_ids

def create_sample_data(client):
    """Create sample quiz results and analytics data"""
    print("📊 Creating sample data...")
    
    db = client.skillaticsDB
    
    # Clear existing results
    db.results.delete_many({})
    print("🗑️ Cleared existing results")
    
    # Get user and question data
    users = list(db.users.find({}, {"email": 1, "role": 1}))
    questions = list(db.questions.find({}))
    
    if not users or not questions:
        print("⚠️ No users or questions found, skipping sample data")
        return
    
    # Create sample results for the student user
    student_user = next((u for u in users if u["role"] == "student"), None)
    if not student_user:
        print("⚠️ No student user found, skipping sample data")
        return
    
    sample_results = []
    
    # Create 8 sample quiz results with realistic data
    for i in range(8):
        # Randomly select 5-10 questions
        selected_questions = random.sample(questions, min(8, len(questions)))
        
        breakdown = []
        score = 0
        
        for question in selected_questions:
            # Realistic performance: 60-85% success rate
            is_correct = random.random() < random.uniform(0.6, 0.85)
            if is_correct:
                score += 1
            
            breakdown.append({
                "question_id": str(question["_id"]),
                "topic": question["topic"],
                "difficulty": question["difficulty"],
                "is_correct": is_correct,
                "points_earned": calculate_points(question["difficulty"], is_correct)
            })
        
        total_points = sum(item["points_earned"] for item in breakdown)
        
        result = {
            "user_email": student_user["email"],
            "user_id": str(student_user["_id"]),
            "score": score,
            "total": len(selected_questions),
            "points_earned": total_points,
            "date_taken": datetime.utcnow() - timedelta(days=random.randint(1, 30)),
            "breakdown": breakdown,
            "quiz_type": "adaptive",
            "time_taken": random.randint(300, 1800)  # 5-30 minutes
        }
        
        sample_results.append(result)
    
    if sample_results:
        db.results.insert_many(sample_results)
        print(f"✅ Created {len(sample_results)} sample quiz results")
        
        # Update student's total points
        total_points = sum(result["points_earned"] for result in sample_results)
        db.users.update_one(
            {"_id": student_user["_id"]},
            {"$set": {"points": total_points}}
        )
        print(f"✅ Updated student with {total_points} total points")
        
        # Create indexes for results
        db.results.create_index("user_email")
        db.results.create_index("date_taken")
        db.results.create_index([("user_email", 1), ("date_taken", -1)])
        print("✅ Created result indexes")

def calculate_points(difficulty, is_correct):
    """Calculate points based on difficulty and correctness"""
    base_points = {1: 10, 2: 20, 3: 30}
    return base_points.get(difficulty, 10) if is_correct else 0

def create_notifications(client):
    """Create sample notifications"""
    print("🔔 Creating notifications...")
    
    db = client.skillaticsDB
    
    # Clear existing notifications
    db.notifications.delete_many({})
    
    notifications = [
        {
            "user_email": "student@skillatics.com",
            "type": "welcome",
            "title": "Welcome to Skillatics!",
            "message": "Start your learning journey by taking your first quiz.",
            "timestamp": datetime.utcnow(),
            "read": False,
            "priority": "high"
        },
        {
            "user_email": "student@skillatics.com", 
            "type": "achievement",
            "title": "First Quiz Complete!",
            "message": "Congratulations on completing your first quiz! Keep up the great work.",
            "timestamp": datetime.utcnow() - timedelta(hours=2),
            "read": False,
            "priority": "medium"
        },
        {
            "user_email": "student@skillatics.com",
            "type": "reminder",
            "title": "Quiz Reminder",
            "message": "You haven't taken a quiz in a while. Practice makes perfect!",
            "timestamp": datetime.utcnow() - timedelta(days=1),
            "read": False,
            "priority": "low"
        }
    ]
    
    result = db.notifications.insert_many(notifications)
    print(f"✅ Created {len(result.inserted_ids)} notifications")
    
    # Create notification indexes
    db.notifications.create_index("user_email")
    db.notifications.create_index("timestamp")
    db.notifications.create_index([("user_email", 1), ("read", 1)])

def main():
    """Main setup function for Atlas database"""
    print("🎓 Setting up Skillatics with MongoDB Atlas...")
    print("=" * 60)
    print(f"Using Atlas URI: {MONGO_URI[:50]}...")
    
    # Create Atlas connection
    client = create_atlas_connection()
    if not client:
        return False
    
    try:
        # Create user roles
        create_user_roles(client)
        
        # Create sample questions
        create_sample_questions(client)
        
        # Create sample data
        create_sample_data(client)
        
        # Create notifications
        create_notifications(client)
        
        print("\n" + "=" * 60)
        print("✅ ATLAS DATABASE SETUP COMPLETED!")
        print("=" * 60)
        print("\n👥 User Roles Created:")
        print("   📚 Student: student@skillatics.com / password123")
        print("   ⚙️  Admin:   admin@skillatics.com / admin123") 
        print("   🏫 TPO:     tpo@skillatics.com / tpo123")
        print("\n📊 Data Created:")
        print("   • 20+ comprehensive questions across 5 topics")
        print("   • 8 sample quiz results with realistic performance")
        print("   • System notifications and achievements")
        print("   • Optimized database indexes")
        print("\n🚀 Ready to start the application!")
        print("   Run: python app.py (backend)")
        print("   Run: npm start (frontend)")
        print("=" * 60)
        
        return True
        
    except Exception as e:
        print(f"❌ Error setting up Atlas database: {e}")
        return False
    
    finally:
        client.close()

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
