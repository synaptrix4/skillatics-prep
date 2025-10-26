#!/usr/bin/env python3
"""
Comprehensive test script for Skillatics
This script tests all features to ensure they work as intended
"""

import requests
import json
import time
import sys
from datetime import datetime

# Configuration
BASE_URL = "http://localhost:5000"
FRONTEND_URL = "http://localhost:3000"

# Test users
USERS = {
    "student": {"email": "student@skillatics.com", "password": "password123"},
    "admin": {"email": "admin@skillatics.com", "password": "admin123"},
    "tpo": {"email": "tpo@skillatics.com", "password": "tpo123"}
}

class SkillaticsTester:
    def __init__(self):
        self.session = requests.Session()
        self.tokens = {}
        self.test_results = []
    
    def log_test(self, test_name, success, message=""):
        """Log test results"""
        status = "✅ PASS" if success else "❌ FAIL"
        print(f"{status} {test_name}")
        if message:
            print(f"   {message}")
        self.test_results.append({
            "test": test_name,
            "success": success,
            "message": message,
            "timestamp": datetime.now().isoformat()
        })
    
    def test_server_connection(self):
        """Test if servers are running"""
        print("\n🔍 Testing Server Connections...")
        
        # Test backend
        try:
            response = requests.get(f"{BASE_URL}/api/test_db", timeout=5)
            if response.status_code == 200:
                self.log_test("Backend Server", True, "Backend is running on port 5000")
            else:
                self.log_test("Backend Server", False, f"Status code: {response.status_code}")
        except Exception as e:
            self.log_test("Backend Server", False, f"Connection failed: {str(e)}")
        
        # Test frontend
        try:
            response = requests.get(FRONTEND_URL, timeout=5)
            if response.status_code == 200:
                self.log_test("Frontend Server", True, "Frontend is running on port 3000")
            else:
                self.log_test("Frontend Server", False, f"Status code: {response.status_code}")
        except Exception as e:
            self.log_test("Frontend Server", False, f"Connection failed: {str(e)}")
    
    def test_authentication(self):
        """Test user authentication for all roles"""
        print("\n🔐 Testing Authentication...")
        
        for role, credentials in USERS.items():
            try:
                response = requests.post(f"{BASE_URL}/api/auth/login", json=credentials)
                if response.status_code == 200:
                    data = response.json()
                    self.tokens[role] = data["access_token"]
                    self.log_test(f"Login - {role.title()}", True, f"Token received")
                else:
                    self.log_test(f"Login - {role.title()}", False, f"Status: {response.status_code}")
            except Exception as e:
                self.log_test(f"Login - {role.title()}", False, f"Error: {str(e)}")
    
    def test_quiz_functionality(self):
        """Test quiz features"""
        print("\n🧠 Testing Quiz Functionality...")
        
        if "student" not in self.tokens:
            self.log_test("Quiz Start", False, "No student token available")
            return
        
        headers = {"Authorization": f"Bearer {self.tokens['student']}"}
        
        # Test quiz start
        try:
            response = requests.get(f"{BASE_URL}/api/quiz/start", headers=headers)
            if response.status_code == 200:
                data = response.json()
                questions = data.get("questions", [])
                self.log_test("Quiz Start", True, f"Got {len(questions)} questions")
                
                # Test quiz submission
                if questions:
                    answers = []
                    for i, question in enumerate(questions[:3]):  # Test with first 3 questions
                        answers.append({
                            "question_id": question["_id"],
                            "answerIndex": 0  # Always select first option
                        })
                    
                    submit_response = requests.post(
                        f"{BASE_URL}/api/quiz/submit",
                        json={"answers": answers},
                        headers=headers
                    )
                    
                    if submit_response.status_code == 200:
                        result = submit_response.json()
                        self.log_test("Quiz Submit", True, f"Score: {result['score']}/{result['total']}")
                    else:
                        self.log_test("Quiz Submit", False, f"Status: {submit_response.status_code}")
            else:
                self.log_test("Quiz Start", False, f"Status: {response.status_code}")
        except Exception as e:
            self.log_test("Quiz Functionality", False, f"Error: {str(e)}")
    
    def test_dashboard_features(self):
        """Test dashboard and analytics"""
        print("\n📊 Testing Dashboard Features...")
        
        if "student" not in self.tokens:
            self.log_test("Student Dashboard", False, "No student token available")
            return
        
        headers = {"Authorization": f"Bearer {self.tokens['student']}"}
        
        # Test student results
        try:
            response = requests.get(f"{BASE_URL}/api/dashboard/my-results", headers=headers)
            if response.status_code == 200:
                data = response.json()
                self.log_test("Student Results", True, f"Found {len(data)} results")
            else:
                self.log_test("Student Results", False, f"Status: {response.status_code}")
        except Exception as e:
            self.log_test("Student Results", False, f"Error: {str(e)}")
        
        # Test analytics
        try:
            response = requests.get(f"{BASE_URL}/api/dashboard/analytics", headers=headers)
            if response.status_code == 200:
                data = response.json()
                self.log_test("Student Analytics", True, f"Overall performance: {data.get('overall_performance', 0)}%")
            else:
                self.log_test("Student Analytics", False, f"Status: {response.status_code}")
        except Exception as e:
            self.log_test("Student Analytics", False, f"Error: {str(e)}")
    
    def test_admin_features(self):
        """Test admin functionality"""
        print("\n⚙️ Testing Admin Features...")
        
        if "admin" not in self.tokens:
            self.log_test("Admin Features", False, "No admin token available")
            return
        
        headers = {"Authorization": f"Bearer {self.tokens['admin']}"}
        
        # Test question management
        try:
            response = requests.get(f"{BASE_URL}/api/questions", headers=headers)
            if response.status_code == 200:
                data = response.json()
                self.log_test("Question Management", True, f"Found {len(data)} questions")
            else:
                self.log_test("Question Management", False, f"Status: {response.status_code}")
        except Exception as e:
            self.log_test("Question Management", False, f"Error: {str(e)}")
        
        # Test system health
        try:
            response = requests.get(f"{BASE_URL}/api/system/health", headers=headers)
            if response.status_code == 200:
                data = response.json()
                self.log_test("System Health", True, f"Status: {data.get('status', 'unknown')}")
            else:
                self.log_test("System Health", False, f"Status: {response.status_code}")
        except Exception as e:
            self.log_test("System Health", False, f"Error: {str(e)}")
    
    def test_tpo_features(self):
        """Test TPO functionality"""
        print("\n🏫 Testing TPO Features...")
        
        if "tpo" not in self.tokens:
            self.log_test("TPO Features", False, "No TPO token available")
            return
        
        headers = {"Authorization": f"Bearer {self.tokens['tpo']}"}
        
        # Test analytics
        try:
            response = requests.get(f"{BASE_URL}/api/tpo/all-student-analytics", headers=headers)
            if response.status_code == 200:
                data = response.json()
                students = data.get("student_performance", [])
                topics = data.get("topic_performance", [])
                self.log_test("TPO Analytics", True, f"Students: {len(students)}, Topics: {len(topics)}")
            else:
                self.log_test("TPO Analytics", False, f"Status: {response.status_code}")
        except Exception as e:
            self.log_test("TPO Analytics", False, f"Error: {str(e)}")
        
        # Test data export
        try:
            response = requests.get(f"{BASE_URL}/api/export/student-data", headers=headers)
            if response.status_code == 200:
                data = response.json()
                records = data.get("total_records", 0)
                self.log_test("Data Export", True, f"Exported {records} records")
            else:
                self.log_test("Data Export", False, f"Status: {response.status_code}")
        except Exception as e:
            self.log_test("Data Export", False, f"Error: {str(e)}")
    
    def test_leaderboard(self):
        """Test leaderboard functionality"""
        print("\n🏆 Testing Leaderboard...")
        
        if "student" not in self.tokens:
            self.log_test("Leaderboard", False, "No student token available")
            return
        
        headers = {"Authorization": f"Bearer {self.tokens['student']}"}
        
        try:
            response = requests.get(f"{BASE_URL}/api/leaderboard", headers=headers)
            if response.status_code == 200:
                data = response.json()
                self.log_test("Leaderboard", True, f"Found {len(data)} users")
            else:
                self.log_test("Leaderboard", False, f"Status: {response.status_code}")
        except Exception as e:
            self.log_test("Leaderboard", False, f"Error: {str(e)}")
    
    def test_notifications(self):
        """Test notification system"""
        print("\n🔔 Testing Notifications...")
        
        if "student" not in self.tokens:
            self.log_test("Notifications", False, "No student token available")
            return
        
        headers = {"Authorization": f"Bearer {self.tokens['student']}"}
        
        try:
            response = requests.get(f"{BASE_URL}/api/notifications/user-notifications", headers=headers)
            if response.status_code == 200:
                data = response.json()
                notifications = data.get("notifications", [])
                self.log_test("Notifications", True, f"Found {len(notifications)} notifications")
            else:
                self.log_test("Notifications", False, f"Status: {response.status_code}")
        except Exception as e:
            self.log_test("Notifications", False, f"Error: {str(e)}")
    
    def test_code_execution(self):
        """Test code execution feature"""
        print("\n💻 Testing Code Execution...")
        
        if "student" not in self.tokens:
            self.log_test("Code Execution", False, "No student token available")
            return
        
        headers = {"Authorization": f"Bearer {self.tokens['student']}"}
        
        try:
            response = requests.post(
                f"{BASE_URL}/api/code/run",
                json={"code": "print('Hello, World!')"},
                headers=headers
            )
            if response.status_code == 200:
                data = response.json()
                self.log_test("Code Execution", True, f"Output: {data.get('stdout', 'No output')}")
            else:
                self.log_test("Code Execution", False, f"Status: {response.status_code}")
        except Exception as e:
            self.log_test("Code Execution", False, f"Error: {str(e)}")
    
    def test_proctoring(self):
        """Test proctoring system"""
        print("\n🔒 Testing Proctoring...")
        
        if "student" not in self.tokens:
            self.log_test("Proctoring", False, "No student token available")
            return
        
        headers = {"Authorization": f"Bearer {self.tokens['student']}"}
        
        try:
            # Simulate image data (base64 encoded dummy image)
            dummy_image = "data:image/jpeg;base64,/9j/4AAQSkZJRgABAQEAYABgAAD/2wBDAAYEBQYFBAYGBQYHBwYIChAKCgkJChQODwwQFxQYGBcUFhYaHSUfGhsjHBYWICwgIyYnKSopGR8tMC0oMCUoKSj/2wBDAQcHBwoIChMKChMoGhYaKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCj/wAARCAABAAEDASIAAhEBAxEB/8QAFQABAQAAAAAAAAAAAAAAAAAAAAv/xAAUEAEAAAAAAAAAAAAAAAAAAAAA/8QAFQEBAQAAAAAAAAAAAAAAAAAAAAX/xAAUEQEAAAAAAAAAAAAAAAAAAAAA/9oADAMBAAIRAxEAPwCdABmX/9k="
            response = requests.post(
                f"{BASE_URL}/api/proctor/validate-frame",
                json={"image": dummy_image},
                headers=headers
            )
            if response.status_code == 200:
                data = response.json()
                self.log_test("Proctoring", True, f"Status: {data.get('flag', 'unknown')}")
            else:
                self.log_test("Proctoring", False, f"Status: {response.status_code}")
        except Exception as e:
            self.log_test("Proctoring", False, f"Error: {str(e)}")
    
    def run_all_tests(self):
        """Run all tests"""
        print("🎓 Skillatics Feature Test Suite")
        print("=" * 50)
        
        # Run all test categories
        self.test_server_connection()
        self.test_authentication()
        self.test_quiz_functionality()
        self.test_dashboard_features()
        self.test_admin_features()
        self.test_tpo_features()
        self.test_leaderboard()
        self.test_notifications()
        self.test_code_execution()
        self.test_proctoring()
        
        # Generate summary
        self.generate_summary()
    
    def generate_summary(self):
        """Generate test summary"""
        print("\n" + "=" * 50)
        print("📊 TEST SUMMARY")
        print("=" * 50)
        
        total_tests = len(self.test_results)
        passed_tests = sum(1 for result in self.test_results if result["success"])
        failed_tests = total_tests - passed_tests
        
        print(f"Total Tests: {total_tests}")
        print(f"✅ Passed: {passed_tests}")
        print(f"❌ Failed: {failed_tests}")
        print(f"Success Rate: {(passed_tests/total_tests)*100:.1f}%")
        
        if failed_tests > 0:
            print("\n❌ Failed Tests:")
            for result in self.test_results:
                if not result["success"]:
                    print(f"   - {result['test']}: {result['message']}")
        
        print("\n" + "=" * 50)
        if failed_tests == 0:
            print("🎉 ALL TESTS PASSED! The system is working perfectly!")
        else:
            print(f"⚠️  {failed_tests} test(s) failed. Please check the issues above.")
        print("=" * 50)

def main():
    """Main function"""
    print("Starting Skillatics Feature Tests...")
    print("Make sure both servers are running:")
    print("  - Backend: http://localhost:5000")
    print("  - Frontend: http://localhost:3000")
    print()
    
    # Wait a moment for user to read
    time.sleep(2)
    
    tester = SkillaticsTester()
    tester.run_all_tests()

if __name__ == "__main__":
    main()

