import React from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import { ThemeProvider, createTheme } from '@mui/material/styles';
import CssBaseline from '@mui/material/CssBaseline';
import { AuthProvider } from './context/AuthContext';
import ProtectedRoute from './components/ProtectedRoute';
import MainLayout from './layout/MainLayout';

// Pages
import Login from './pages/Login';
import Register from './pages/Register';
import StudentDashboard from './pages/StudentDashboard';
import QuizPage from './pages/QuizPage';
import CodeEditor from './pages/CodeEditor';
import Leaderboard from './pages/Leaderboard';
import AdminDashboard from './pages/AdminDashboard';
import TPODashboard from './pages/TPODashboard';
import AdvancedAnalyticsPage from './pages/AdvancedAnalyticsPage';
import SystemHealthPage from './pages/SystemHealthPage';
import DataExportPage from './pages/DataExportPage';
import NotFound from './pages/NotFound';

// Create Material-UI theme
const theme = createTheme({
  palette: {
    primary: {
      main: '#1976d2',
    },
    secondary: {
      main: '#dc004e',
    },
  },
  typography: {
    fontFamily: '"Roboto", "Helvetica", "Arial", sans-serif',
  },
});

// Home component that redirects based on authentication
const Home = () => {
  const token = localStorage.getItem('skillatics_token');
  const user = localStorage.getItem('skillatics_user');
  
  if (token && user) {
    try {
      const userData = JSON.parse(user);
      if (userData.role === 'admin') {
        return <Navigate to="/admin" replace />;
      } else if (userData.role === 'tpo') {
        return <Navigate to="/tpo-dashboard" replace />;
      } else {
        return <Navigate to="/dashboard" replace />;
      }
    } catch (error) {
      return <Navigate to="/login" replace />;
    }
  }
  
  return <Navigate to="/login" replace />;
};

function App() {
  return (
    <ThemeProvider theme={theme}>
      <CssBaseline />
      <AuthProvider>
        <Router>
          <Routes>
            {/* Public routes */}
            <Route path="/login" element={<Login />} />
            <Route path="/register" element={<Register />} />
            <Route path="/" element={<Home />} />
            
            {/* Protected routes with MainLayout */}
            <Route path="/dashboard" element={
              <ProtectedRoute>
                <MainLayout>
                  <StudentDashboard />
                </MainLayout>
              </ProtectedRoute>
            } />
            
            <Route path="/quiz" element={
              <ProtectedRoute>
                <MainLayout>
                  <QuizPage />
                </MainLayout>
              </ProtectedRoute>
            } />
            
            <Route path="/code-editor" element={
              <ProtectedRoute>
                <MainLayout>
                  <CodeEditor />
                </MainLayout>
              </ProtectedRoute>
            } />
            
            <Route path="/leaderboard" element={
              <ProtectedRoute>
                <MainLayout>
                  <Leaderboard />
                </MainLayout>
              </ProtectedRoute>
            } />
            
            <Route path="/advanced-analytics" element={
              <ProtectedRoute>
                <MainLayout>
                  <AdvancedAnalyticsPage />
                </MainLayout>
              </ProtectedRoute>
            } />
            
            <Route path="/admin" element={
              <ProtectedRoute requiredRoles={['admin']}>
                <MainLayout>
                  <AdminDashboard />
                </MainLayout>
              </ProtectedRoute>
            } />
            
            <Route path="/tpo-dashboard" element={
              <ProtectedRoute requiredRoles={['tpo', 'admin']}>
                <MainLayout>
                  <TPODashboard />
                </MainLayout>
              </ProtectedRoute>
            } />
            
            <Route path="/data-export" element={
              <ProtectedRoute requiredRoles={['tpo', 'admin']}>
                <MainLayout>
                  <DataExportPage />
                </MainLayout>
              </ProtectedRoute>
            } />
            
            <Route path="/system-health" element={
              <ProtectedRoute requiredRoles={['admin']}>
                <MainLayout>
                  <SystemHealthPage />
                </MainLayout>
              </ProtectedRoute>
            } />
            
            {/* 404 route */}
            <Route path="*" element={<NotFound />} />
          </Routes>
        </Router>
      </AuthProvider>
    </ThemeProvider>
  );
}

export default App;