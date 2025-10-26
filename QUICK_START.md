# Skillatics - Quick Start Guide

## 🚀 Get Started in 3 Steps

### Step 1: Initialize Database with Sample Data

Run this command from the project root directory:

```bash
python init_sample_data.py
```

This will:
- Add 15 sample quiz questions across different topics
- Create 3 test user accounts (student, admin, TPO)
- Display login credentials

**Test Accounts Created:**
- **Student**: student@test.com / password123
- **Admin**: admin@test.com / admin123
- **TPO**: tpo@test.com / tpo123

### Step 2: Start the Backend Server

Open a terminal and run:

```bash
cd backend
python app.py
```

The backend will start on **http://localhost:5000**

You should see:
```
MongoDB connected successfully.
 * Running on http://127.0.0.1:5000
```

### Step 3: Start the Frontend Server

Open a **NEW** terminal and run:

```bash
cd frontend
npm start
```

The frontend will start on **http://localhost:3000**

Your browser should automatically open to the login page.

## 📋 What to Do After Login

### As a Student (student@test.com)
1. **Dashboard** - View your performance (will be empty initially)
2. **Take Quiz** - Start taking quizzes to see data populate
3. **Code Editor** - Practice coding (simulated execution)
4. **Leaderboard** - See top performers
5. **Advanced Analytics** - View detailed performance insights

### As an Admin (admin@test.com)
1. **Admin Panel** - Manage quiz questions
2. **Add Questions** - Create new quiz questions
3. **System Health** - Monitor system metrics
4. **All Student Features** - Access everything students can

### As a TPO (tpo@test.com)
1. **TPO Dashboard** - View institutional analytics
2. **Student Performance** - Track all students
3. **Topic Performance** - Analyze topic-wise results
4. **Data Export** - Export student data
5. **All Student Features** - Access everything students can

## 🎯 Testing the Complete Flow

1. **Login as Student** (student@test.com / password123)
2. Click **"Take Quiz"** in the sidebar
3. Select a topic (e.g., "Programming")
4. Answer the questions
5. Submit the quiz
6. Go to **Dashboard** to see your results and analytics
7. Check **Leaderboard** to see your ranking

8. **Logout** and login as **Admin** (admin@test.com / admin123)
9. Go to **Admin Panel** to see all questions
10. Click **"Add Question"** to create a new question
11. Go to **System Health** to see system metrics

12. **Logout** and login as **TPO** (tpo@test.com / tpo123)
13. Go to **TPO Dashboard** to see student analytics
14. View **Student Performance** and **Topic Performance** tabs

## ⚠️ Troubleshooting

### "Failed to fetch data" Error

**Check these:**

1. **Is the backend running?**
   - Open http://localhost:5000/api/test_db in your browser
   - You should see a JSON response
   - If not, restart the backend server

2. **Is MongoDB connected?**
   - Check the backend terminal for "MongoDB connected successfully"
   - Verify your MONGO_URI in `backend/.env`

3. **CORS Issues?**
   - The backend should show API requests in the terminal
   - If you see CORS errors in browser console, the backend CORS is configured to allow all origins

4. **Port conflicts?**
   - Backend should be on port 5000
   - Frontend should be on port 3000
   - Make sure no other apps are using these ports

### Empty Dashboard

This is normal if:
- You just created your account
- You haven't taken any quizzes yet

**Solution:** Click "Take Quiz" and complete at least one quiz to see data.

### No Questions Available

**Solution:** Run the initialization script:
```bash
python init_sample_data.py
```

Or login as admin and add questions manually.

## 📊 Database Collections

Your MongoDB database (`skillaticsDB`) has these collections:

- **users** - User accounts with roles and points
- **questions** - Quiz questions with topics and difficulty
- **results** - Quiz results with detailed breakdowns
- **test_collection** - Database connectivity test

## 🔧 Advanced Configuration

### Change Backend Port

Edit `backend/app.py` (last line):
```python
app.run(port=5000, debug=True)  # Change 5000 to your port
```

Also update `frontend/src/api/authAxios.js`:
```javascript
baseURL: 'http://localhost:5000'  // Change to match backend
```

### Add More Questions

1. Login as admin
2. Go to Admin Panel
3. Click "Add Question"
4. Fill in the form and submit

### Reset Database

To start fresh:
1. Delete all documents from collections in MongoDB
2. Run `python init_sample_data.py` again

## 📞 Need Help?

Common issues and solutions:

| Issue | Solution |
|-------|----------|
| Backend won't start | Check if MongoDB URI is set in `.env` |
| Frontend won't start | Run `npm install` in frontend folder |
| Can't login | Make sure you ran `init_sample_data.py` |
| No data showing | Take at least one quiz first |
| CORS errors | Backend CORS is configured, try restarting backend |

## ✅ Success Checklist

- [ ] MongoDB is running and connected
- [ ] Sample data is initialized
- [ ] Backend server is running on port 5000
- [ ] Frontend server is running on port 3000
- [ ] Can login with test credentials
- [ ] Can take a quiz
- [ ] Can see results on dashboard
- [ ] Admin can add questions
- [ ] TPO can see analytics

---

**Ready to start? Run these commands:**

```bash
# Terminal 1 - Initialize data (one time only)
python init_sample_data.py

# Terminal 2 - Start backend
cd backend
python app.py

# Terminal 3 - Start frontend
cd frontend
npm start
```

🎉 **Enjoy using Skillatics!**
