# 🎓 Skillatics - Complete Setup Guide

A comprehensive learning management system with quiz functionality, proctoring, analytics, and role-based access control.

## 🚀 Quick Start (Automated Setup)

### Prerequisites
- Python 3.8+ with pip
- Node.js 16+ with npm
- MongoDB (local or cloud)

### One-Command Setup
```bash
# Clone the repository (if not already done)
git clone <repository-url>
cd skillatics

# Run the automated setup script
python setup_and_start.py
```

This script will:
- ✅ Install all dependencies
- ✅ Set up the database with sample data
- ✅ Create default users
- ✅ Start both servers
- ✅ Open the application in your browser

## 📋 Manual Setup (Step by Step)

### 1. Backend Setup

```bash
cd backend

# Install Python dependencies
pip install -r requirements.txt

# Set up database with sample data
python setup_database.py

# Start the backend server
python app.py
```

The backend will run on `http://localhost:5000`

### 2. Frontend Setup

```bash
cd frontend

# Install Node.js dependencies
npm install

# Start the frontend server
npm start
```

The frontend will run on `http://localhost:3000`

## 👥 Default Users

The system comes with three pre-configured user types:

| Role | Email | Password | Access Level |
|------|-------|----------|--------------|
| **Student** | student@skillatics.com | password123 | Take quizzes, view dashboard, leaderboard |
| **Admin** | admin@skillatics.com | admin123 | Full system access, manage questions, system health |
| **TPO** | tpo@skillatics.com | tpo123 | View analytics, export data, student performance |

## 🎯 Features Overview

### For Students
- 📊 **Personal Dashboard** - View performance metrics and quiz history
- 🧠 **Adaptive Quizzes** - AI-powered difficulty adjustment
- 🏆 **Leaderboard** - Compete with other students
- 📈 **Analytics** - Track improvement over time
- 💻 **Code Editor** - Practice programming skills
- 🔒 **Proctoring** - Secure exam environment

### For TPOs (Training & Placement Officers)
- 📊 **Institution Analytics** - View all student performance
- 📈 **Topic Analysis** - Identify skill gaps across topics
- 📤 **Data Export** - Export performance reports
- 👥 **Student Management** - Monitor individual progress

### For Admins
- ⚙️ **Question Management** - Add, edit, and manage quiz questions
- 🏥 **System Health** - Monitor system performance
- 📊 **Advanced Analytics** - Deep insights into system usage
- 🔧 **System Configuration** - Manage system settings

## 🗄️ Database Structure

### Collections
- **users** - User accounts with roles and points
- **questions** - Quiz questions with topics and difficulty
- **results** - Quiz attempt results and analytics
- **notifications** - System notifications for users

### Sample Data
The system includes:
- 15+ sample questions across multiple topics (Aptitude, Mathematics, Programming, Science, General)
- Sample quiz results for testing
- Pre-configured user accounts
- System notifications

## 🔧 Configuration

### Environment Variables
Create a `.env` file in the backend directory:

```env
MONGO_URI=mongodb://localhost:27017/skillaticsDB
JWT_SECRET_KEY=your-secret-key-here
FLASK_ENV=development
FLASK_DEBUG=True
```

### MongoDB Setup
1. **Local MongoDB**: Install MongoDB locally and ensure it's running
2. **Cloud MongoDB**: Use MongoDB Atlas and update the MONGO_URI

## 🧪 Testing the System

### 1. Login as Student
- Go to `http://localhost:3000`
- Login with `student@skillatics.com` / `password123`
- Navigate to "Take Quiz" to test the quiz functionality
- Check the dashboard for analytics

### 2. Login as Admin
- Login with `admin@skillatics.com` / `admin123`
- Go to "Admin Panel" to manage questions
- Check "System Health" for monitoring

### 3. Login as TPO
- Login with `tpo@skillatics.com` / `tpo123`
- View "TPO Dashboard" for institution analytics
- Test "Data Export" functionality

## 🎨 UI Features

### Responsive Design
- Mobile-friendly interface
- Material-UI components
- Dark/light theme support

### Navigation
- Role-based menu system
- Sidebar navigation
- Breadcrumb navigation

### Real-time Features
- Live notifications
- Real-time proctoring
- Dynamic leaderboard updates

## 🔒 Security Features

### Authentication
- JWT-based authentication
- Role-based access control
- Secure password hashing with bcrypt

### Proctoring
- Webcam monitoring
- Face detection
- Cheating prevention

### Data Protection
- Input validation
- SQL injection prevention
- XSS protection

## 📊 Analytics & Reporting

### Student Analytics
- Performance trends
- Skill gap analysis
- Improvement tracking

### Institutional Analytics
- Overall performance metrics
- Topic-wise analysis
- Student comparison

### Export Options
- JSON data export
- CSV report generation
- Performance summaries

## 🚨 Troubleshooting

### Common Issues

1. **MongoDB Connection Error**
   - Ensure MongoDB is running
   - Check connection string in .env file

2. **Port Already in Use**
   - Kill existing processes on ports 3000/5000
   - Use different ports if needed

3. **Dependencies Not Found**
   - Run `pip install -r requirements.txt` (backend)
   - Run `npm install` (frontend)

4. **Database Setup Failed**
   - Check MongoDB permissions
   - Ensure database name is correct

### Logs and Debugging
- Backend logs: Check terminal output
- Frontend logs: Check browser console
- Database logs: Check MongoDB logs

## 🔄 Development

### Adding New Features
1. Backend: Add routes in `app.py`
2. Frontend: Create components in `src/components/`
3. Database: Update models and add sample data

### Code Structure
```
skillatics/
├── backend/
│   ├── app.py              # Main Flask application
│   ├── setup_database.py   # Database initialization
│   └── requirements.txt    # Python dependencies
├── frontend/
│   ├── src/
│   │   ├── components/     # Reusable components
│   │   ├── pages/         # Page components
│   │   ├── context/       # React context
│   │   └── api/          # API utilities
│   └── package.json       # Node.js dependencies
└── setup_and_start.py     # Automated setup script
```

## 📞 Support

If you encounter any issues:
1. Check the troubleshooting section
2. Verify all prerequisites are installed
3. Check the console logs for errors
4. Ensure MongoDB is running and accessible

## 🎉 Success!

Once everything is running, you should see:
- ✅ Backend server running on port 5000
- ✅ Frontend server running on port 3000
- ✅ Database populated with sample data
- ✅ All three user types working
- ✅ All features accessible and functional

Happy learning with Skillatics! 🎓

