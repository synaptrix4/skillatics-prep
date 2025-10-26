#!/usr/bin/env python3
"""
Database setup script for Skillatics
This script initializes the MongoDB database with sample data and creates default users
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

# MongoDB connection
MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/skillaticsDB")
client = MongoClient(MONGO_URI)
db = client.skillaticsDB

def hash_password(password):
    """Hash a password using bcrypt"""
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

def create_default_users():
    """Create default users for testing"""
    print("Creating default users...")
    
    # Clear existing users
    db.users.delete_many({})
    
    # Create users with different roles
    users = [
        {
            "email": "student@skillatics.com",
            "password": hash_password("password123"),
            "role": "student",
            "points": 0,
            "created_at": datetime.utcnow()
        },
        {
            "email": "admin@skillatics.com", 
            "password": hash_password("admin123"),
            "role": "admin",
            "points": 0,
            "created_at": datetime.utcnow()
        },
        {
            "email": "tpo@skillatics.com",
            "password": hash_password("tpo123"),
            "role": "tpo", 
            "points": 0,
            "created_at": datetime.utcnow()
        }
    ]
    
    result = db.users.insert_many(users)
    print(f"Created {len(result.inserted_ids)} default users")
    return result.inserted_ids

def create_sample_questions():
    """Create sample questions for different topics"""
    print("Creating sample questions...")
    
    # Clear existing questions
    db.questions.delete_many({})
    
    # Sample aptitude questions
    aptitude_questions = [
        {
            "questionText": "What is the next number in the sequence: 2, 4, 8, 16, ?",
            "options": ["24", "32", "28", "20"],
            "correctAnswerIndex": 1,
            "topic": "Aptitude",
            "difficulty": 1,
            "time_limit": 60
        },
        {
            "questionText": "If a train travels 120 km in 2 hours, what is its speed?",
            "options": ["60 km/h", "40 km/h", "80 km/h", "100 km/h"],
            "correctAnswerIndex": 0,
            "topic": "Aptitude", 
            "difficulty": 1,
            "time_limit": 60
        },
        {
            "questionText": "What is 25% of 200?",
            "options": ["40", "50", "60", "80"],
            "correctAnswerIndex": 1,
            "topic": "Aptitude",
            "difficulty": 1,
            "time_limit": 60
        },
        {
            "questionText": "If 5 workers can complete a job in 10 days, how many days will 10 workers take?",
            "options": ["5 days", "10 days", "15 days", "20 days"],
            "correctAnswerIndex": 0,
            "topic": "Aptitude",
            "difficulty": 2,
            "time_limit": 90
        },
        {
            "questionText": "What is the value of x in the equation: 2x + 5 = 15?",
            "options": ["5", "10", "7.5", "3"],
            "correctAnswerIndex": 0,
            "topic": "Mathematics",
            "difficulty": 2,
            "time_limit": 90
        },
        {
            "questionText": "Which of the following is a prime number?",
            "options": ["15", "17", "21", "25"],
            "correctAnswerIndex": 1,
            "topic": "Mathematics",
            "difficulty": 1,
            "time_limit": 60
        },
        {
            "questionText": "What is the area of a circle with radius 7 cm?",
            "options": ["154 cm²", "44 cm²", "49 cm²", "22 cm²"],
            "correctAnswerIndex": 0,
            "topic": "Mathematics",
            "difficulty": 2,
            "time_limit": 90
        },
        {
            "questionText": "What does HTML stand for?",
            "options": ["HyperText Markup Language", "High Tech Modern Language", "Home Tool Markup Language", "Hyperlink and Text Markup Language"],
            "correctAnswerIndex": 0,
            "topic": "Programming",
            "difficulty": 1,
            "time_limit": 60
        },
        {
            "questionText": "Which programming language is known for its use in data science?",
            "options": ["Java", "Python", "C++", "JavaScript"],
            "correctAnswerIndex": 1,
            "topic": "Programming",
            "difficulty": 1,
            "time_limit": 60
        },
        {
            "questionText": "What is the time complexity of binary search?",
            "options": ["O(n)", "O(log n)", "O(n²)", "O(1)"],
            "correctAnswerIndex": 1,
            "topic": "Programming",
            "difficulty": 3,
            "time_limit": 120
        },
        {
            "questionText": "What is the chemical symbol for Gold?",
            "options": ["Go", "Gd", "Au", "Ag"],
            "correctAnswerIndex": 2,
            "topic": "Science",
            "difficulty": 1,
            "time_limit": 60
        },
        {
            "questionText": "What is the speed of light in vacuum?",
            "options": ["3 × 10⁸ m/s", "3 × 10⁶ m/s", "3 × 10⁹ m/s", "3 × 10⁷ m/s"],
            "correctAnswerIndex": 0,
            "topic": "Science",
            "difficulty": 2,
            "time_limit": 90
        },
        {
            "questionText": "Which planet is known as the Red Planet?",
            "options": ["Venus", "Mars", "Jupiter", "Saturn"],
            "correctAnswerIndex": 1,
            "topic": "Science",
            "difficulty": 1,
            "time_limit": 60
        },
        {
            "questionText": "What is the capital of Australia?",
            "options": ["Sydney", "Melbourne", "Canberra", "Perth"],
            "correctAnswerIndex": 2,
            "topic": "General",
            "difficulty": 1,
            "time_limit": 60
        },
        {
            "questionText": "Who wrote 'Romeo and Juliet'?",
            "options": ["Charles Dickens", "William Shakespeare", "Jane Austen", "Mark Twain"],
            "correctAnswerIndex": 1,
            "topic": "General",
            "difficulty": 1,
            "time_limit": 60
        }
    ]
    
    result = db.questions.insert_many(aptitude_questions)
    print(f"Created {len(result.inserted_ids)} sample questions")
    return result.inserted_ids

def create_sample_results():
    """Create sample quiz results for testing"""
    print("Creating sample quiz results...")
    
    # Clear existing results
    db.results.delete_many({})
    
    # Get user emails
    users = list(db.users.find({}, {"email": 1, "role": 1}))
    user_emails = [user["email"] for user in users if user["role"] == "student"]
    
    if not user_emails:
        print("No student users found, skipping sample results")
        return
    
    # Get questions for creating realistic results
    questions = list(db.questions.find({}))
    if not questions:
        print("No questions found, skipping sample results")
        return
    
    # Create sample results for the student
    student_email = user_emails[0]
    sample_results = []
    
    # Create 5 sample quiz results
    for i in range(5):
        # Randomly select 5-10 questions
        selected_questions = random.sample(questions, min(8, len(questions)))
        
        breakdown = []
        score = 0
        
        for question in selected_questions:
            # Randomly determine if answer is correct (70% chance)
            is_correct = random.random() < 0.7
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
            "user_email": student_email,
            "user_id": str(db.users.find_one({"email": student_email})["_id"]),
            "score": score,
            "total": len(selected_questions),
            "points_earned": total_points,
            "date_taken": datetime.utcnow() - timedelta(days=random.randint(1, 30)),
            "breakdown": breakdown
        }
        
        sample_results.append(result)
    
    if sample_results:
        db.results.insert_many(sample_results)
        print(f"Created {len(sample_results)} sample quiz results")
        
        # Update user points
        total_points = sum(result["points_earned"] for result in sample_results)
        db.users.update_one(
            {"email": student_email},
            {"$set": {"points": total_points}}
        )
        print(f"Updated {student_email} with {total_points} total points")

def calculate_points(difficulty, is_correct):
    """Calculate points based on difficulty and correctness"""
    base_points = {1: 10, 2: 20, 3: 30}
    return base_points.get(difficulty, 10) if is_correct else 0

def create_notifications():
    """Create sample notifications"""
    print("Creating sample notifications...")
    
    # Clear existing notifications
    db.notifications.delete_many({})
    
    notifications = [
        {
            "user_email": "student@skillatics.com",
            "type": "achievement",
            "title": "Welcome to Skillatics!",
            "message": "Start your learning journey by taking your first quiz.",
            "timestamp": datetime.utcnow(),
            "read": False
        },
        {
            "user_email": "student@skillatics.com", 
            "type": "reminder",
            "title": "Quiz Reminder",
            "message": "You haven't taken a quiz in 3 days. Keep up the momentum!",
            "timestamp": datetime.utcnow() - timedelta(hours=2),
            "read": False
        }
    ]
    
    result = db.notifications.insert_many(notifications)
    print(f"Created {len(result.inserted_ids)} sample notifications")

def main():
    """Main setup function"""
    print("Setting up Skillatics database...")
    print("=" * 50)
    
    try:
        # Test connection
        client.admin.command('ping')
        print("✓ Connected to MongoDB")
        
        # Create collections and indexes
        print("Creating database indexes...")
        db.users.create_index("email", unique=True)
        db.questions.create_index("topic")
        db.questions.create_index("difficulty")
        db.results.create_index("user_email")
        db.results.create_index("date_taken")
        db.notifications.create_index("user_email")
        print("✓ Database indexes created")
        
        # Create default data
        create_default_users()
        create_sample_questions()
        create_sample_results()
        create_notifications()
        
        print("=" * 50)
        print("✓ Database setup completed successfully!")
        print("\nDefault users created:")
        print("Student: student@skillatics.com / password123")
        print("Admin: admin@skillatics.com / admin123") 
        print("TPO: tpo@skillatics.com / tpo123")
        print("\nYou can now start the application and test all features!")
        
    except Exception as e:
        print(f"Error setting up database: {e}")
        return False
    
    finally:
        client.close()
    
    return True

if __name__ == "__main__":
    main()

