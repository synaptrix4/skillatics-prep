# Skillatics MVP Setup Instructions

## Prerequisites
- Python 3.7+
- Node.js 14+
- MongoDB (running locally or MongoDB Atlas)

## Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Activate the virtual environment:
   ```bash
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. Create a `.env` file in the backend directory with your MongoDB URI:
   ```
   MONGO_URI=mongodb://localhost:27017/skillaticsDB
   ```
   Or for MongoDB Atlas:
   ```
   MONGO_URI=mongodb+srv://username:password@cluster.mongodb.net/skillaticsDB
   ```

4. Install dependencies (if not already installed):
   ```bash
   pip install flask flask-pymongo flask-cors python-dotenv flask-bcrypt flask-jwt-extended
   ```

5. Run the Flask server:
   ```bash
   python app.py
   ```
   The backend will run on http://localhost:5000

## Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Start the React development server:
   ```bash
   npm start
   ```
   The frontend will run on http://localhost:3000

## Usage

1. **Register a new user**: Go to http://localhost:3000/register
2. **Login**: Go to http://localhost:3000/login
3. **Take a quiz**: Go to http://localhost:3000/quiz (requires login)
4. **View results**: Go to http://localhost:3000/dashboard (requires login)
5. **Admin functions**: Go to http://localhost:3000/admin (requires admin role)

## Creating an Admin User

To create an admin user, you can either:
1. Manually update the database to change a user's role to "admin"
2. Or modify the registration endpoint temporarily to create admin users

## Features

- **User Authentication**: Register and login with JWT tokens
- **Quiz System**: Take quizzes with random questions
- **Results Tracking**: View your quiz history and scores
- **Admin Panel**: Add new questions to the database
- **Responsive Design**: Works on desktop and mobile

## Database Collections

- `users`: User accounts with email, password, and role
- `questions`: Quiz questions with options and correct answers
- `results`: Quiz results with scores and timestamps
- `test_collection`: For testing database connectivity

## API Endpoints

- `GET /api/test_db` - Test database connection
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login user
- `POST /api/questions` - Add question (admin only)
- `GET /api/quiz/start` - Start quiz (authenticated)
- `POST /api/quiz/submit` - Submit quiz answers (authenticated)
- `GET /api/dashboard/my-results` - Get user results (authenticated)


