# 🎓 Skillatics - MongoDB Atlas Setup Guide

## 🚀 Quick Start with Your MongoDB Atlas Database

This guide will help you set up Skillatics to use your existing MongoDB Atlas database with 3 user roles and comprehensive sample data.

### 📋 Prerequisites
- MongoDB Atlas account with a cluster
- Python 3.8+ with pip
- Node.js 16+ with npm
- Your Atlas connection string

### 🔗 Step 1: Get Your Atlas Connection String

1. **Log into MongoDB Atlas** (https://cloud.mongodb.com)
2. **Go to your cluster** and click "Connect"
3. **Choose "Connect your application"**
4. **Copy the connection string** - it looks like:
   ```
   mongodb+srv://username:password@cluster.mongodb.net/database
   ```

### 🚀 Step 2: Automated Setup (Recommended)

```bash
# Run the Atlas setup script
python setup_atlas_skillatics.py
```

This script will:
- ✅ Configure your Atlas connection
- ✅ Install all dependencies
- ✅ Create 3 user roles in your Atlas database
- ✅ Add comprehensive sample data
- ✅ Start both servers

### 📝 Step 3: Manual Configuration (Alternative)

If you prefer manual setup:

#### 1. Configure Environment
```bash
# Copy the Atlas configuration template
cp backend/atlas_config.txt backend/.env

# Edit the .env file with your Atlas connection string
# Update: MONGO_URI=mongodb+srv://username:password@cluster.mongodb.net/skillaticsDB
```

#### 2. Install Dependencies
```bash
# Backend
cd backend
pip install -r requirements.txt

# Frontend
cd frontend
npm install
```

#### 3. Setup Atlas Database
```bash
# Create users and sample data in your Atlas database
cd backend
python setup_atlas_database.py
```

#### 4. Start Servers
```bash
# Backend (Terminal 1)
cd backend
python app.py

# Frontend (Terminal 2)
cd frontend
npm start
```

## 👥 User Roles Created in Your Atlas Database

### 📚 Student Account
- **Email**: `student@skillatics.com`
- **Password**: `password123`
- **Features**: Take quizzes, view dashboard, leaderboard, analytics

### ⚙️ Admin Account
- **Email**: `admin@skillatics.com`
- **Password**: `admin123`
- **Features**: Manage questions, system health, full system access

### 🏫 TPO Account
- **Email**: `tpo@skillatics.com`
- **Password**: `tpo123`
- **Features**: View analytics, export data, student performance

## 📊 Sample Data Created in Atlas

### 🗄️ Database Collections

#### `users` Collection
- 3 user documents with roles and profiles
- Indexed on email and role for performance

#### `questions` Collection
- 20+ comprehensive questions across 5 topics:
  - **Aptitude**: Logical reasoning, math problems
  - **Mathematics**: Algebra, geometry, calculus
  - **Programming**: Languages, algorithms, concepts
  - **Science**: Physics, chemistry, biology
  - **General**: Geography, history, literature
- Indexed on topic and difficulty

#### `results` Collection
- 8 sample quiz results with realistic performance data
- Detailed breakdown by topic and difficulty
- Points calculation and scoring

#### `notifications` Collection
- Welcome messages and achievements
- System notifications for users

### 📈 Sample Analytics Data
- **Performance Metrics**: Realistic scores (60-85% success rate)
- **Topic Analysis**: Performance across different subjects
- **Time Tracking**: Quiz completion times
- **Points System**: Earned points based on difficulty

## 🎯 Features Available

### For Students
- 📊 **Personal Dashboard** with performance analytics
- 🧠 **Adaptive Quizzes** with AI-powered difficulty
- 🏆 **Leaderboard** and points system
- 📈 **Progress Tracking** and improvement trends
- 💻 **Code Editor** for programming practice
- 🔒 **Proctoring System** with webcam monitoring

### For TPOs
- 📊 **Institution Analytics** for all students
- 📈 **Topic Performance** analysis
- 📤 **Data Export** in JSON/CSV formats
- 👥 **Student Management** and monitoring

### For Admins
- ⚙️ **Question Management** system
- 🏥 **System Health** monitoring
- 📊 **Advanced Analytics** and insights
- 🔧 **System Configuration** and management

## 🔧 Atlas Configuration Details

### Connection String Format
```
mongodb+srv://username:password@cluster.mongodb.net/skillaticsDB
```

### Required Atlas Settings
1. **Network Access**: Add your IP address to whitelist
2. **Database User**: Create a user with read/write permissions
3. **Connection String**: Use the provided format

### Environment Variables
```env
MONGO_URI=mongodb+srv://username:password@cluster.mongodb.net/skillaticsDB
JWT_SECRET_KEY=skillatics-production-secret-key-2024
FLASK_ENV=development
FLASK_DEBUG=True
```

## 🧪 Testing Your Setup

### Run the Test Suite
```bash
python test_all_features.py
```

This will test:
- ✅ Atlas database connection
- ✅ User authentication for all roles
- ✅ Quiz functionality
- ✅ Analytics and reporting
- ✅ All features and endpoints

### Manual Testing
1. **Access the application**: http://localhost:3000
2. **Login with any of the 3 accounts**
3. **Test features based on your role**:
   - Students: Take quizzes, view dashboard
   - Admins: Manage questions, system health
   - TPOs: View analytics, export data

## 📊 Atlas Database Structure

### Collections Created
```javascript
// users collection
{
  "_id": ObjectId,
  "email": "student@skillatics.com",
  "password": "hashed_password",
  "role": "student",
  "points": 0,
  "created_at": ISODate,
  "profile": {
    "name": "Student User",
    "institution": "Skillatics University",
    "department": "Computer Science"
  }
}

// questions collection
{
  "_id": ObjectId,
  "questionText": "What is the next number in the sequence: 2, 4, 8, 16, ?",
  "options": ["24", "32", "28", "20"],
  "correctAnswerIndex": 1,
  "topic": "Aptitude",
  "difficulty": 1,
  "time_limit": 60,
  "explanation": "Each number is multiplied by 2"
}

// results collection
{
  "_id": ObjectId,
  "user_email": "student@skillatics.com",
  "user_id": ObjectId,
  "score": 6,
  "total": 8,
  "points_earned": 120,
  "date_taken": ISODate,
  "breakdown": [...],
  "quiz_type": "adaptive",
  "time_taken": 900
}
```

### Indexes Created
- `users.email` (unique)
- `users.role`
- `questions.topic`
- `questions.difficulty`
- `questions.topic + difficulty` (compound)
- `results.user_email`
- `results.date_taken`
- `results.user_email + date_taken` (compound)

## 🚨 Troubleshooting

### Common Issues

1. **Atlas Connection Failed**
   - Check your connection string format
   - Verify username and password
   - Ensure your IP is whitelisted
   - Check network connectivity

2. **Authentication Errors**
   - Verify database user permissions
   - Check if user has read/write access
   - Ensure database name is correct

3. **Data Not Created**
   - Check if setup script ran successfully
   - Verify Atlas connection in logs
   - Ensure database permissions are correct

### Debug Steps
1. **Test Atlas connection**:
   ```bash
   cd backend
   python -c "from pymongo import MongoClient; import os; client = MongoClient(os.getenv('MONGO_URI')); print('Connected:', client.admin.command('ping'))"
   ```

2. **Check environment variables**:
   ```bash
   cd backend
   python -c "import os; print('MONGO_URI:', os.getenv('MONGO_URI'))"
   ```

3. **Verify data creation**:
   - Check your Atlas dashboard
   - Look for `skillaticsDB` database
   - Verify collections: `users`, `questions`, `results`, `notifications`

## 🎉 Success!

Once everything is working, you'll have:
- ✅ **3 user roles** in your Atlas database
- ✅ **Comprehensive sample data** for testing
- ✅ **Full feature set** working with Atlas
- ✅ **Real-time analytics** and reporting
- ✅ **Scalable architecture** with Atlas

### Access Information
- **Frontend**: http://localhost:3000
- **Backend**: http://localhost:5000
- **Database**: Your MongoDB Atlas cluster

### Next Steps
1. **Customize questions** for your institution
2. **Add more users** through the registration system
3. **Configure analytics** for your specific needs
4. **Set up monitoring** and alerts

**Your Skillatics system is now fully integrated with MongoDB Atlas! 🎓**

