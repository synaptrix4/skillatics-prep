import React, { useState, useEffect } from 'react';
import {
  Box,
  Container,
  Typography,
  Card,
  CardContent,
  Grid,
  CircularProgress,
  Alert,
  Tabs,
  Tab
} from '@mui/material';
import {
  DataGrid,
  GridToolbar
} from '@mui/x-data-grid';
import authAxios from '../api/authAxios';

const TPODashboard = () => {
  const [analytics, setAnalytics] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [tabValue, setTabValue] = useState(0);

  useEffect(() => {
    fetchAnalytics();
  }, []);

  const fetchAnalytics = async () => {
    try {
      setLoading(true);
      const response = await authAxios.get('/api/tpo/all-student-analytics');
      setAnalytics(response.data);
    } catch (error) {
      setError(error.response?.data?.error || 'Failed to fetch analytics');
    } finally {
      setLoading(false);
    }
  };

  const studentColumns = [
    { field: 'user_email', headerName: 'Student Email', width: 250 },
    { field: 'percentage', headerName: 'Performance %', width: 150 },
    { field: 'questions_attempted', headerName: 'Questions Attempted', width: 180 }
  ];

  const topicColumns = [
    { field: 'topic', headerName: 'Topic', width: 200 },
    { field: 'percentage', headerName: 'Average Performance %', width: 200 },
    { field: 'questions_attempted', headerName: 'Total Questions', width: 180 }
  ];

  const studentRows = analytics?.student_performance?.map((student, index) => ({
    id: index + 1,
    ...student
  })) || [];

  const topicRows = analytics?.topic_performance?.map((topic, index) => ({
    id: index + 1,
    ...topic
  })) || [];

  const handleTabChange = (event, newValue) => {
    setTabValue(newValue);
  };

  if (loading) {
    return (
      <Box display="flex" justifyContent="center" alignItems="center" minHeight="50vh">
        <CircularProgress />
      </Box>
    );
  }

  if (error) {
    return (
      <Container maxWidth="lg">
        <Typography variant="h4" gutterBottom>
          TPO Dashboard - Institution Analytics
        </Typography>
        <Alert severity="error" sx={{ mt: 2 }}>
          {error}
        </Alert>
        <Alert severity="info" sx={{ mt: 2 }}>
          Make sure the backend server is running on http://localhost:5000
        </Alert>
      </Container>
    );
  }

  return (
    <Container maxWidth="lg">
      <Typography variant="h4" gutterBottom>
        TPO Dashboard - Institution Analytics
      </Typography>
      
      {(!analytics?.student_performance || analytics.student_performance.length === 0) && (
        <Alert severity="info" sx={{ mb: 3 }}>
          No student data available yet. Students need to take quizzes first.
        </Alert>
      )}

      <Box sx={{ borderBottom: 1, borderColor: 'divider', mb: 3 }}>
        <Tabs value={tabValue} onChange={handleTabChange}>
          <Tab label="Student Performance" />
          <Tab label="Topic Performance" />
        </Tabs>
      </Box>

      {tabValue === 0 && (
        <Card>
          <CardContent>
            <Typography variant="h6" gutterBottom>
              Student Performance Analytics
            </Typography>
            <Box sx={{ height: 600, width: '100%' }}>
              <DataGrid
                rows={studentRows}
                columns={studentColumns}
                pageSize={10}
                rowsPerPageOptions={[10, 25, 50]}
                components={{ Toolbar: GridToolbar }}
                disableSelectionOnClick
              />
            </Box>
          </CardContent>
        </Card>
      )}

      {tabValue === 1 && (
        <Card>
          <CardContent>
            <Typography variant="h6" gutterBottom>
              Topic Performance Analytics
            </Typography>
            <Box sx={{ height: 600, width: '100%' }}>
              <DataGrid
                rows={topicRows}
                columns={topicColumns}
                pageSize={10}
                rowsPerPageOptions={[10, 25, 50]}
                components={{ Toolbar: GridToolbar }}
                disableSelectionOnClick
              />
            </Box>
          </CardContent>
        </Card>
      )}

      {/* Summary Cards */}
      <Grid container spacing={3} sx={{ mt: 2 }}>
        <Grid item xs={12} md={4}>
          <Card>
            <CardContent>
              <Typography color="textSecondary" gutterBottom>
                Total Students
              </Typography>
              <Typography variant="h4">
                {analytics?.student_performance?.length || 0}
              </Typography>
            </CardContent>
          </Card>
        </Grid>
        
        <Grid item xs={12} md={4}>
          <Card>
            <CardContent>
              <Typography color="textSecondary" gutterBottom>
                Average Performance
              </Typography>
              <Typography variant="h4">
                {analytics?.student_performance?.length > 0 
                  ? Math.round(analytics.student_performance.reduce((sum, student) => sum + student.percentage, 0) / analytics.student_performance.length)
                  : 0}%
              </Typography>
            </CardContent>
          </Card>
        </Grid>
        
        <Grid item xs={12} md={4}>
          <Card>
            <CardContent>
              <Typography color="textSecondary" gutterBottom>
                Total Topics
              </Typography>
              <Typography variant="h4">
                {analytics?.topic_performance?.length || 0}
              </Typography>
            </CardContent>
          </Card>
        </Grid>
      </Grid>
    </Container>
  );
};

export default TPODashboard;


