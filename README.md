# Skillatics - Production-Ready Full-Stack Application

A comprehensive, production-ready skill assessment platform built with Flask and React, featuring Material-UI design, advanced analytics, proctoring capabilities, and role-based access control.

## 🚀 Features

### Core Features
- **User Authentication & Authorization** - JWT-based authentication with role-based access control
- **Adaptive Quiz System** - Intelligent question selection based on difficulty and topic
- **Real-time Proctoring** - Webcam-based exam monitoring (simulated)
- **Advanced Analytics** - Comprehensive performance tracking and skill gap analysis
- **Code Editor Integration** - Monaco Editor with code execution simulation
- **Gamification** - Points system and leaderboard
- **Professional UI/UX** - Material-UI components with responsive design

### User Roles
- **Student** - Take quizzes, view results, access code editor
- **TPO (Training & Placement Officer)** - View institutional analytics and student performance
- **Admin** - Manage questions, view all analytics, system administration

## 🛠 Tech Stack

### Backend
- **Flask** - Web framework
- **MongoDB** - Database with PyMongo
- **JWT Authentication** - Secure token-based auth
- **Pandas** - Data analysis and analytics
- **OpenCV** - Computer vision for proctoring
- **Bcrypt** - Password hashing

### Frontend
- **React 19** - UI framework
- **Material-UI (MUI)** - Component library
- **React Router DOM** - Navigation
- **Chart.js** - Data visualization
- **Monaco Editor** - Code editing
- **React Webcam** - Camera integration

## 📁 Project Structure

```
skillatics/
├── backend/
│   ├── app.py                 # Main Flask application
│   ├── venv/                  # Python virtual environment
│   └── .env                   # Environment variables
├── frontend/
│   ├── src/
│   │   ├── components/        # Reusable components
│   │   ├── pages/            # Page components
│   │   ├── layout/           # Layout components
│   │   ├── context/          # React context
│   │   ├── api/              # API utilities
│   │   └── App.js            # Main app component
│   └── package.json          # Frontend dependencies
└── README.md                 # This file
```

## 🚀 Quick Start

### Prerequisites
- Python 3.7+
- Node.js 14+
- MongoDB (local or Atlas)

### Backend Setup

1. **Navigate to backend directory**
   ```bash
   cd backend
   ```

2. **Activate virtual environment**
   ```bash
   # Windows
   venv\Scripts\activate
   
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Create .env file**
   ```env
   MONGO_URI=mongodb://localhost:27017/skillaticsDB
   # Or for MongoDB Atlas:
   # MONGO_URI=mongodb+srv://username:password@cluster.mongodb.net/skillaticsDB
   ```

4. **Install dependencies** (already installed)
   ```bash
   pip install flask flask-pymongo flask-cors python-dotenv flask-bcrypt flask-jwt-extended pandas opencv-python
   ```

5. **Run the Flask server**
   ```bash
   python app.py
   ```
   Backend runs on http://localhost:5000

### Frontend Setup

1. **Navigate to frontend directory**
   ```bash
   cd frontend
   ```

2. **Install dependencies** (already installed)
   ```bash
   npm install
   ```

3. **Start the React development server**
   ```bash
   npm start
   ```
   Frontend runs on http://localhost:3000

### Quick Start Scripts

**Windows:**
```bash
start_servers.bat
```

**Linux/macOS:**
```bash
chmod +x start_servers.sh
./start_servers.sh
```

## 📊 API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - User login

### Quiz System
- `GET /api/quiz/start` - Start quiz with adaptive logic
- `POST /api/quiz/submit` - Submit quiz answers

### Analytics
- `GET /api/dashboard/my-results` - Get user's quiz results
- `GET /api/dashboard/analytics` - Get skill gap analysis
- `GET /api/tpo/all-student-analytics` - Get institutional analytics

### Admin Functions
- `GET /api/questions` - Get all questions (admin only)
- `POST /api/questions` - Add new question (admin only)

### Gamification
- `GET /api/leaderboard` - Get top 10 users by points

### Code & Proctoring
- `POST /api/code/run` - Run code (simulated)
- `POST /api/proctor/validate-frame` - Validate proctoring frame (simulated)

## 🎯 Usage Guide

### For Students
1. **Register/Login** - Create account or sign in
2. **Take Quiz** - Start adaptive quizzes with proctoring
3. **View Results** - Check performance and skill gaps
4. **Code Editor** - Practice coding problems
5. **Leaderboard** - Compete with other students

### For TPOs
1. **Institutional Analytics** - View student performance across the institution
2. **Topic Analysis** - Identify common skill gaps
3. **Student Monitoring** - Track individual student progress

### For Admins
1. **Question Management** - Add, edit, and manage quiz questions
2. **System Analytics** - Access all system data and analytics
3. **User Management** - Monitor all user activities

## 🔒 Security Features

- **JWT Authentication** - Secure token-based authentication
- **Role-based Access Control** - Different permissions for different roles
- **Password Hashing** - Bcrypt for secure password storage
- **CORS Protection** - Cross-origin request security
- **Input Validation** - Server-side validation for all inputs

## 📈 Analytics & Reporting

### Student Analytics
- Performance tracking over time
- Skill gap identification by topic
- Points earned and leaderboard position
- Detailed quiz result breakdowns

### Institutional Analytics (TPO)
- Overall student performance metrics
- Topic-wise performance analysis
- Comparative analytics across students
- Trend analysis and insights

## 🎨 UI/UX Features

- **Material-UI Design** - Professional, clean interface
- **Responsive Layout** - Works on desktop and mobile
- **Dark/Light Themes** - Customizable appearance
- **Interactive Charts** - Data visualization with Chart.js
- **Real-time Updates** - Live data updates and notifications

## 🚧 Development Notes

### Backend Architecture
- Modular Flask application with clear separation of concerns
- Database abstraction layer with MongoDB
- Comprehensive error handling and logging
- RESTful API design principles

### Frontend Architecture
- Component-based React architecture
- Context API for state management
- Material-UI for consistent design
- Responsive design patterns

### Database Schema
- **users** - User accounts with roles and points
- **questions** - Quiz questions with difficulty levels
- **results** - Detailed quiz results with analytics
- **test_collection** - Database connectivity testing

## 🔮 Future Enhancements

- **Real Code Execution** - Integration with Judge0 or Docker
- **Advanced Proctoring** - Full face recognition implementation
- **AI-Powered Analytics** - Machine learning insights
- **Mobile App** - React Native mobile application
- **Video Proctoring** - Advanced video monitoring
- **Plagiarism Detection** - Code similarity analysis

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## 📞 Support

For support and questions, please contact the development team or create an issue in the repository.

---

**Skillatics** - Empowering education through technology 🚀