import os
import json
import time
import random
import logging
from datetime import datetime, timedelta
from flask import Flask, jsonify, request
from flask_pymongo import PyMongo
from flask_cors import CORS
from dotenv import load_dotenv
from flask_bcrypt import Bcrypt
from flask_jwt_extended import create_access_token, get_jwt_identity, jwt_required, JWTManager
from bson import ObjectId
import pandas as pd
import cv2
import numpy as np
import base64
from io import BytesIO
from PIL import Image
from functools import wraps
import hashlib

# Load environment variables from .env file
load_dotenv()

app = Flask(__name__)

# --- Configuration ---
CORS(app, resources={r"/api/*": {"origins": "*"}}) # Allow cross-origin requests

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Request logging decorator
def log_request(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        logger.info(f"Request: {request.method} {request.path} from {request.remote_addr}")
        return f(*args, **kwargs)
    return decorated_function

# Error handling decorator
def handle_errors(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        try:
            return f(*args, **kwargs)
        except Exception as e:
            logger.error(f"Error in {f.__name__}: {str(e)}")
            return jsonify({"error": "Internal server error", "details": str(e)}), 500
    return decorated_function

# Get MongoDB URI - Use Atlas connection
mongo_uri = os.getenv("MONGO_URI")
if not mongo_uri:
    print("❌ MONGO_URI environment variable is required for Atlas connection")
    print("Please set your MongoDB Atlas connection string in the .env file")
    print("Example: MONGO_URI=mongodb+srv://username:password@cluster.mongodb.net/skillaticsDB")
    raise ValueError("MONGO_URI environment variable is required")
app.config["MONGO_URI"] = mongo_uri

# Configure JWT
app.config["JWT_SECRET_KEY"] = "skillatics-production-secret-key-2024" 
jwt = JWTManager(app)

# --- Initialize Extensions ---
try:
    mongo = PyMongo(app)
    print("MongoDB connected successfully.")
except Exception as e:
    print(f"Error connecting to MongoDB: {e}")
    mongo = None

bcrypt = Bcrypt(app)

# --- Helper Functions ---
def get_db():
    if mongo:
        return mongo.cx["skillaticsDB"]
    print("MongoDB connection is not available.")
    return None

def calculate_points(difficulty, is_correct):
    """Calculate points based on difficulty and correctness"""
    base_points = {1: 10, 2: 20, 3: 30}
    return base_points.get(difficulty, 10) if is_correct else 0

# Simple in-memory cache for frequently accessed data
cache = {}

def get_cached_data(key, fetch_function, ttl=300):
    """Get data from cache or fetch if expired"""
    if key in cache:
        data, timestamp = cache[key]
        if time.time() - timestamp < ttl:
            return data
    
    data = fetch_function()
    cache[key] = (data, time.time())
    return data

def clear_cache():
    """Clear all cached data"""
    cache.clear()

def calculate_adaptive_difficulty(user_email, topic):
    """Calculate adaptive difficulty based on user performance"""
    db = get_db()
    if not db:
        return 1
    
    # Get user's performance history for this topic
    results = db.results.find({"user_email": user_email})
    
    topic_performance = []
    for result in results:
        for breakdown in result.get('breakdown', []):
            if breakdown.get('topic') == topic:
                topic_performance.append(breakdown.get('is_correct', False))
    
    if not topic_performance:
        return 1  # Start with easy if no history
    
    # Calculate success rate
    success_rate = sum(topic_performance) / len(topic_performance)
    
    # Adaptive difficulty logic
    if success_rate >= 0.8:
        return 3  # Hard
    elif success_rate >= 0.6:
        return 2  # Medium
    else:
        return 1  # Easy

def require_role(required_role):
    """Decorator to require specific role"""
    def decorator(f):
        def decorated_function(*args, **kwargs):
            current_user = get_jwt_identity()
            if current_user['role'] not in required_role:
                return jsonify({"error": "Insufficient permissions"}), 403
            return f(*args, **kwargs)
        decorated_function.__name__ = f.__name__
        return decorated_function
    return decorator

# --- API Routes ---

# Test endpoint
@app.route('/api/test_db', methods=['GET'])
def test_db_connection():
    db = get_db()
    if db is None:
        return jsonify({"error": "Database connection not established."}), 500
    try:
        db.test_collection.insert_one({"message": "Hello from Flask & MongoDB!", "timestamp": datetime.utcnow()})
        result = db.test_collection.find_one({"message": "Hello from Flask & MongoDB!"})
        if result:
            result.pop('_id', None)
            return jsonify(result), 200
        else:
            return jsonify({"error": "Failed to write/read from DB"}), 500
    except Exception as e:
        print(f"Error in test_db_connection: {e}") 
        return jsonify({"error": str(e)}), 500

# --- Authentication Routes ---

@app.route('/api/auth/register', methods=['POST'])
def register():
    db = get_db()
    if db is None: 
        return jsonify({"error": "DB not connected"}), 500

    data = request.get_json()
    email = data.get('email')
    password = data.get('password')

    if not email or not password:
        return jsonify({"error": "Email and password are required"}), 400

    # Check if user already exists
    if db.users.find_one({"email": email}):
        return jsonify({"error": "Email already registered"}), 400

    # Hash the password
    hashed_password = bcrypt.generate_password_hash(password).decode('utf-8')

    # Insert new user with default 'student' role and 0 points
    user_id = db.users.insert_one({
        "email": email,
        "password": hashed_password,
        "role": "student",
        "points": 0
    }).inserted_id

    return jsonify({"message": "User registered successfully", "user_id": str(user_id)}), 201

@app.route('/api/auth/login', methods=['POST'])
def login():
    db = get_db()
    if db is None: 
        return jsonify({"error": "DB not connected"}), 500

    data = request.get_json()
    email = data.get('email')
    password = data.get('password')

    if not email or not password:
        return jsonify({"error": "Email and password are required"}), 400

    user = db.users.find_one({"email": email})

    # Check if user exists and password is correct
    if user and bcrypt.check_password_hash(user['password'], password):
        # Create a JWT token
        identity_data = {"email": user['email'], "role": user['role'], "id": str(user['_id'])}
        access_token = create_access_token(identity=identity_data)
        
        # Return token and user data
        user_data = {
            "id": str(user['_id']),
            "email": user['email'],
            "role": user['role'],
            "points": user.get('points', 0)
        }
        
        return jsonify({
            "access_token": access_token,
            "user": user_data
        }), 200
    else:
        return jsonify({"error": "Invalid email or password"}), 401

# --- Admin Routes ---

@app.route('/api/questions', methods=['GET'])
@jwt_required()
@require_role(['admin'])
def get_questions():
    db = get_db()
    if db is None: 
        return jsonify({"error": "DB not connected"}), 500

    questions = []
    for q in db.questions.find():
        q['_id'] = str(q['_id'])
        questions.append(q)

    return jsonify(questions), 200

@app.route('/api/questions', methods=['POST'])
@jwt_required()
@require_role(['admin'])
def add_question():
    db = get_db()
    if db is None:
        return jsonify({"error": "DB not connected"}), 500

    data = request.get_json()

    try:
        question_id = db.questions.insert_one({
            "questionText": data.get('questionText'),
            "options": data.get('options'),
            "correctAnswerIndex": data.get('correctAnswerIndex'),
            "topic": data.get('topic'),
            "difficulty": data.get('difficulty', 1)
        }).inserted_id

        return jsonify({
            "message": "Question added successfully",
            "question_id": str(question_id)
        }), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 400


# --- Quiz Routes ---

@app.route('/api/quiz/start', methods=['GET'])
@jwt_required()
@log_request
@handle_errors
def start_quiz():
    db = get_db()
    if db is None:
        return jsonify({"error": "DB not connected"}), 500

    current_user = get_jwt_identity()
    user_email = current_user['email']

    # Get query parameters
    difficulty = request.args.get('difficulty', None, type=int)
    topic = request.args.get('topic', None)
    quiz_type = request.args.get('type', 'adaptive')  # adaptive, practice, exam

    try:
        questions = []

        if quiz_type == 'adaptive' and topic:
            # Advanced adaptive logic
            adaptive_difficulty = calculate_adaptive_difficulty(user_email, topic)
            difficulty = adaptive_difficulty

            # Get questions with adaptive difficulty
            query = {"topic": topic, "difficulty": difficulty}
            questions_cursor = db.questions.find(query)
            questions_list = list(questions_cursor)

            # If not enough questions, get mixed difficulties
            if len(questions_list) < 5:
                query = {"topic": topic}
                questions_cursor = db.questions.find(query)
                questions_list = list(questions_cursor)
        else:
            # Standard logic
            query = {}
            if difficulty:
                query["difficulty"] = difficulty
            if topic:
                query["topic"] = topic

            questions_cursor = db.questions.find(query)
            questions_list = list(questions_cursor)

        # If no questions found, get random questions
        if not questions_list:
            questions_cursor = db.questions.aggregate([{"$sample": {"size": 10}}])
            questions_list = list(questions_cursor)

        # Shuffle and take up to 10 questions
        random.shuffle(questions_list)
        questions_list = questions_list[:10]

        # Format questions
        for q in questions_list:
            question_data = {
                "_id": str(q["_id"]),
                "questionText": q["questionText"],
                "options": q["options"],
                "topic": q["topic"],
                "difficulty": q.get("difficulty", 1),
                "time_limit": q.get("time_limit", 60)  # seconds per question
            }
            questions.append(question_data)

        # Log quiz start
        logger.info(
            f"Quiz started for user {user_email}: {len(questions)} questions, type: {quiz_type}"
        )

        return jsonify({
            "questions": questions,
            "quiz_type": quiz_type,
            "adaptive_difficulty": difficulty if quiz_type == 'adaptive' else None,
            "total_questions": len(questions)
        }), 200

    except Exception as e:
        logger.error(f"Error starting quiz for {user_email}: {str(e)}")
        return jsonify({"error": str(e)}), 500


@app.route('/api/quiz/submit', methods=['POST'])
@jwt_required()
def submit_quiz():
    db = get_db()
    if db is None: 
        return jsonify({"error": "DB not connected"}), 500

    data = request.get_json()
    answers = data.get('answers', [])
    
    if not answers:
        return jsonify({"error": "No answers provided"}), 400

    # Get user info from JWT
    current_user = get_jwt_identity()
    user_email = current_user['email']
    user_id = current_user['id']

    try:
        score = 0
        total = len(answers)
        breakdown = []
        total_points_earned = 0
        
        for answer in answers:
            question_id = answer.get('question_id')
            user_answer_index = answer.get('answerIndex')
            
            # Get the question from database
            question = db.questions.find_one({"_id": ObjectId(question_id)})
            
            if question:
                is_correct = question['correctAnswerIndex'] == user_answer_index
                if is_correct:
                    score += 1
                
                # Calculate points earned
                difficulty = question.get('difficulty', 1)
                points_earned = calculate_points(difficulty, is_correct)
                total_points_earned += points_earned
                
                # Add to breakdown
                breakdown.append({
                    "question_id": question_id,
                    "topic": question['topic'],
                    "difficulty": difficulty,
                    "is_correct": is_correct,
                    "points_earned": points_earned
                })
        
        # Save the detailed result
        result_data = {
            "user_email": user_email,
            "user_id": user_id,
            "score": score,
            "total": total,
            "points_earned": total_points_earned,
            "date_taken": datetime.utcnow(),
            "breakdown": breakdown
        }
        db.results.insert_one(result_data)
        
        # Update user's total points
        db.users.update_one(
            {"_id": ObjectId(user_id)},
            {"$inc": {"points": total_points_earned}}
        )
        
        return jsonify({
            "score": score, 
            "total": total,
            "points_earned": total_points_earned
        }), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# --- Student Dashboard Routes ---

@app.route('/api/dashboard/my-results', methods=['GET'])
@jwt_required()
def get_my_results():
    db = get_db()
    if db is None: 
        return jsonify({"error": "DB not connected"}), 500

    current_user = get_jwt_identity()
    user_email = current_user['email']

    try:
        results_cursor = db.results.find({"user_email": user_email}).sort("date_taken", -1)
        
        results = []
        for result in results_cursor:
            result_data = {
                "_id": str(result["_id"]),
                "score": result["score"],
                "total": result["total"],
                "points_earned": result.get("points_earned", 0),
                "date_taken": result["date_taken"].isoformat()
            }
            results.append(result_data)
        
        return jsonify(results), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/dashboard/analytics', methods=['GET'])
@jwt_required()
def get_analytics():
    db = get_db()
    if db is None: 
        return jsonify({"error": "DB not connected"}), 500

    current_user = get_jwt_identity()
    user_email = current_user['email']

    try:
        # Get all results for the user
        results_cursor = db.results.find({"user_email": user_email})
        results = list(results_cursor)
        
        if not results:
            return jsonify({"skill_gaps": [], "overall_performance": 0}), 200
        
        # Extract breakdown data for pandas analysis
        all_breakdowns = []
        for result in results:
            all_breakdowns.extend(result.get('breakdown', []))
        
        if not all_breakdowns:
            return jsonify({"skill_gaps": [], "overall_performance": 0}), 200
        
        # Convert to DataFrame for analysis
        df = pd.DataFrame(all_breakdowns)
        
        # Calculate skill gaps by topic
        topic_performance = df.groupby('topic')['is_correct'].agg(['mean', 'count']).reset_index()
        topic_performance['percentage'] = (topic_performance['mean'] * 100).round(2)
        
        skill_gaps = []
        for _, row in topic_performance.iterrows():
            skill_gaps.append({
                "topic": row['topic'],
                "percentage": row['percentage'],
                "questions_attempted": int(row['count'])
            })
        
        # Calculate overall performance
        overall_performance = (df['is_correct'].mean() * 100).round(2)
        
        return jsonify({
            "skill_gaps": skill_gaps,
            "overall_performance": overall_performance,
            "total_questions_attempted": len(df),
            "improvement_trend": calculate_improvement_trend(user_email)
        }), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

def calculate_improvement_trend(user_email):
    """Calculate improvement trend over time"""
    db = get_db()
    if not db:
        return []
    
    # Get results sorted by date
    results = list(db.results.find({"user_email": user_email}).sort("date_taken", 1))
    
    if len(results) < 2:
        return []
    
    # Calculate moving average of performance
    trend = []
    window_size = min(5, len(results))
    
    for i in range(len(results) - window_size + 1):
        window_results = results[i:i + window_size]
        avg_score = sum(r['score'] / r['total'] for r in window_results) / len(window_results)
        trend.append({
            "date": window_results[-1]['date_taken'].isoformat(),
            "performance": round(avg_score * 100, 2)
        })
    
    return trend

# --- TPO/Faculty Routes ---

@app.route('/api/tpo/all-student-analytics', methods=['GET'])
@jwt_required()
@require_role(['tpo', 'admin'])
def get_all_student_analytics():
    db = get_db()
    if db is None: 
        return jsonify({"error": "DB not connected"}), 500

    try:
        # Get all results from all users
        results_cursor = db.results.find()
        results = list(results_cursor)
        
        if not results:
            return jsonify({"student_performance": [], "topic_performance": []}), 200
        
        # Convert to DataFrame for analysis
        all_breakdowns = []
        for result in results:
            for breakdown in result.get('breakdown', []):
                breakdown['user_email'] = result['user_email']
                breakdown['date_taken'] = result['date_taken']
            all_breakdowns.extend(result.get('breakdown', []))
        
        if not all_breakdowns:
            return jsonify({"student_performance": [], "topic_performance": []}), 200
        
        df = pd.DataFrame(all_breakdowns)
        
        # Student performance analytics
        student_performance = df.groupby('user_email')['is_correct'].agg(['mean', 'count']).reset_index()
        student_performance['percentage'] = (student_performance['mean'] * 100).round(2)
        
        student_analytics = []
        for _, row in student_performance.iterrows():
            student_analytics.append({
                "user_email": row['user_email'],
                "percentage": row['percentage'],
                "questions_attempted": int(row['count'])
            })
        
        # Topic performance across institution
        topic_performance = df.groupby('topic')['is_correct'].agg(['mean', 'count']).reset_index()
        topic_performance['percentage'] = (topic_performance['mean'] * 100).round(2)
        
        topic_analytics = []
        for _, row in topic_performance.iterrows():
            topic_analytics.append({
                "topic": row['topic'],
                "percentage": row['percentage'],
                "questions_attempted": int(row['count'])
            })
        
        return jsonify({
            "student_performance": student_analytics,
            "topic_performance": topic_analytics
        }), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# --- Gamification Routes ---

@app.route('/api/leaderboard', methods=['GET'])
@jwt_required()
def get_leaderboard():
    db = get_db()
    if db is None: 
        return jsonify({"error": "DB not connected"}), 500

    try:
        # Get top 10 users by points
        users_cursor = db.users.find().sort("points", -1).limit(10)
        
        leaderboard = []
        for user in users_cursor:
            leaderboard.append({
                "email": user['email'],
                "points": user.get('points', 0),
                "role": user['role']
            })
        
        return jsonify(leaderboard), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# --- Code Sandbox Routes (Stubs) ---

@app.route('/api/code/run', methods=['POST'])
@jwt_required()
def run_code():
    data = request.get_json()
    code = data.get('code', '')
    
    # Simulate code execution
    time.sleep(0.5)  # Simulate processing time
    
    # Mock successful execution
    return jsonify({
        "stdout": "Simulation successful: Code executed without errors",
        "stderr": "",
        "exit_code": 0,
        "execution_time": "0.5s"
    }), 200

# --- Proctoring Routes (Stubs) ---

@app.route('/api/proctor/validate-frame', methods=['POST'])
@jwt_required()
def validate_frame():
    data = request.get_json()
    image_data = data.get('image')
    
    # Simulate CV processing time
    time.sleep(0.05)  # 50ms
    
    # Mock face detection result
    return jsonify({
        "flag": "ok",
        "confidence": 0.95,
        "faces_detected": 1,
        "timestamp": datetime.utcnow().isoformat()
    }), 200

# --- Advanced Analytics Routes ---

@app.route('/api/analytics/performance-insights', methods=['GET'])
@jwt_required()
@require_role(['tpo', 'admin'])
def get_performance_insights():
    """Get advanced performance insights for TPOs and Admins"""
    db = get_db()
    if db is None: 
        return jsonify({"error": "DB not connected"}), 500

    try:
        # Get all results for analysis
        results_cursor = db.results.find()
        results = list(results_cursor)
        
        if not results:
            return jsonify({"insights": []}), 200
        
        # Convert to DataFrame for analysis
        all_breakdowns = []
        for result in results:
            for breakdown in result.get('breakdown', []):
                breakdown['user_email'] = result['user_email']
                breakdown['date_taken'] = result['date_taken']
                breakdown['overall_score'] = result['score'] / result['total']
            all_breakdowns.extend(result.get('breakdown', []))
        
        if not all_breakdowns:
            return jsonify({"insights": []}), 200
        
        df = pd.DataFrame(all_breakdowns)
        
        # Advanced insights
        insights = []
        
        # Topic difficulty analysis
        topic_difficulty = df.groupby(['topic', 'difficulty'])['is_correct'].agg(['mean', 'count']).reset_index()
        for _, row in topic_difficulty.iterrows():
            if row['count'] >= 5:  # Minimum sample size
                insights.append({
                    "type": "topic_difficulty",
                    "topic": row['topic'],
                    "difficulty": int(row['difficulty']),
                    "success_rate": round(row['mean'] * 100, 2),
                    "sample_size": int(row['count'])
                })
        
        # Performance trends
        df['date'] = pd.to_datetime(df['date_taken']).dt.date
        daily_performance = df.groupby('date')['is_correct'].mean().reset_index()
        
        if len(daily_performance) > 1:
            trend = daily_performance['is_correct'].pct_change().iloc[-1]
            insights.append({
                "type": "performance_trend",
                "trend_direction": "improving" if trend > 0 else "declining",
                "trend_percentage": round(abs(trend) * 100, 2)
            })
        
        return jsonify({"insights": insights}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/export/student-data', methods=['GET'])
@jwt_required()
@require_role(['tpo', 'admin'])
def export_student_data():
    """Export student data for reporting"""
    db = get_db()
    if db is None: 
        return jsonify({"error": "DB not connected"}), 500

    try:
        # Get all student results
        results_cursor = db.results.find()
        results = list(results_cursor)
        
        # Format data for export
        export_data = []
        for result in results:
            export_data.append({
                "student_email": result['user_email'],
                "score": result['score'],
                "total_questions": result['total'],
                "percentage": round((result['score'] / result['total']) * 100, 2),
                "points_earned": result.get('points_earned', 0),
                "date_taken": result['date_taken'].isoformat(),
                "topic_breakdown": result.get('breakdown', [])
            })
        
        return jsonify({
            "export_data": export_data,
            "total_records": len(export_data),
            "export_date": datetime.utcnow().isoformat()
        }), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/notifications/user-notifications', methods=['GET'])
@jwt_required()
def get_user_notifications():
    """Get notifications for the current user"""
    current_user = get_jwt_identity()
    user_email = current_user['email']
    
    # Simulate notifications (in production, these would come from a notifications collection)
    notifications = []
    
    # Check for achievements
    db = get_db()
    if db:
        # Check if user has taken any quizzes
        quiz_count = db.results.count_documents({"user_email": user_email})
        if quiz_count == 1:
            notifications.append({
                "id": "first_quiz",
                "type": "achievement",
                "title": "First Quiz Complete!",
                "message": "Congratulations on completing your first quiz!",
                "timestamp": datetime.utcnow().isoformat()
            })
        
        # Check for improvement
        if quiz_count >= 5:
            recent_results = list(db.results.find({"user_email": user_email}).sort("date_taken", -1).limit(5))
            if len(recent_results) >= 5:
                recent_avg = sum(r['score'] / r['total'] for r in recent_results) / len(recent_results)
                older_results = list(db.results.find({"user_email": user_email}).sort("date_taken", -1).skip(5).limit(5))
                if len(older_results) >= 5:
                    older_avg = sum(r['score'] / r['total'] for r in older_results) / len(older_results)
                    if recent_avg > older_avg + 0.1:  # 10% improvement
                        notifications.append({
                            "id": "improvement",
                            "type": "achievement",
                            "title": "Great Improvement!",
                            "message": f"Your performance has improved by {round((recent_avg - older_avg) * 100)}%!",
                            "timestamp": datetime.utcnow().isoformat()
                        })
    
    return jsonify({"notifications": notifications}), 200

@app.route('/api/system/health', methods=['GET'])
@jwt_required()
@require_role(['admin'])
def system_health():
    """Get system health metrics"""
    db = get_db()
    if db is None: 
        return jsonify({"error": "DB not connected"}), 500

    try:
        # Get system metrics
        total_users = db.users.count_documents({})
        total_questions = db.questions.count_documents({})
        total_results = db.results.count_documents({})
        
        # Get recent activity (last 24 hours)
        yesterday = datetime.utcnow() - timedelta(days=1)
        recent_results = db.results.count_documents({"date_taken": {"$gte": yesterday}})
        
        # Get cache status
        cache_status = {
            "cache_size": len(cache),
            "cache_keys": list(cache.keys())
        }
        
        return jsonify({
            "status": "healthy",
            "metrics": {
                "total_users": total_users,
                "total_questions": total_questions,
                "total_results": total_results,
                "recent_activity_24h": recent_results,
                "cache_status": cache_status
            },
            "timestamp": datetime.utcnow().isoformat()
        }), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# --- Run the App ---

if __name__ == '__main__':
    app.run(port=5000, debug=True)