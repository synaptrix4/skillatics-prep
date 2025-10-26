import React, { useState, useEffect } from 'react';
import {
  Box,
  Container,
  Typography,
  Card,
  CardContent,
  Grid,
  CircularProgress,
  Alert
} from '@mui/material';
import {
  DataGrid,
  GridToolbar
} from '@mui/x-data-grid';
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  BarElement,
  Title,
  Tooltip,
  Legend,
} from 'chart.js';
import { Bar } from 'react-chartjs-2';
import authAxios from '../api/authAxios';

ChartJS.register(
  CategoryScale,
  LinearScale,
  BarElement,
  Title,
  Tooltip,
  Legend
);

const StudentDashboard = () => {
  const [results, setResults] = useState([]);
  const [analytics, setAnalytics] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    fetchData();
  }, []);

  const fetchData = async () => {
    try {
      setLoading(true);
      const [resultsResponse, analyticsResponse] = await Promise.all([
        authAxios.get('/api/dashboard/my-results'),
        authAxios.get('/api/dashboard/analytics')
      ]);
      
      setResults(resultsResponse.data);
      setAnalytics(analyticsResponse.data);
    } catch (error) {
      setError(error.response?.data?.error || 'Failed to fetch data');
    } finally {
      setLoading(false);
    }
  };

  const columns = [
    { field: 'id', headerName: 'ID', width: 90 },
    {
      field: 'score',
      headerName: 'Score',
      width: 100,
      renderCell: (params) => `${params.value}/${params.row.total}`
    },
    {
      field: 'percentage',
      headerName: 'Percentage',
      width: 120,
      renderCell: (params) => `${Math.round((params.row.score / params.row.total) * 100)}%`
    },
    {
      field: 'points_earned',
      headerName: 'Points Earned',
      width: 130
    },
    {
      field: 'date_taken',
      headerName: 'Date Taken',
      width: 200,
      renderCell: (params) => new Date(params.value).toLocaleString()
    }
  ];

  const rows = results.map((result, index) => ({
    id: index + 1,
    ...result
  }));

  const chartData = analytics ? {
    labels: analytics.skill_gaps.map(gap => gap.topic),
    datasets: [
      {
        label: 'Performance %',
        data: analytics.skill_gaps.map(gap => gap.percentage),
        backgroundColor: 'rgba(54, 162, 235, 0.2)',
        borderColor: 'rgba(54, 162, 235, 1)',
        borderWidth: 1,
      },
    ],
  } : null;

  const chartOptions = {
    responsive: true,
    plugins: {
      legend: {
        position: 'top',
      },
      title: {
        display: true,
        text: 'Skill Gap Analysis by Topic',
      },
    },
    scales: {
      y: {
        beginAtZero: true,
        max: 100,
        title: {
          display: true,
          text: 'Performance (%)'
        }
      }
    }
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
          My Dashboard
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
        My Dashboard
      </Typography>
      
      {results.length === 0 && (
        <Alert severity="info" sx={{ mb: 3 }}>
          Welcome to Skillatics! You haven't taken any quizzes yet. Click on "Take Quiz" in the sidebar to get started.
        </Alert>
      )}
      
      <Grid container spacing={3}>
        {/* Overall Performance Card */}
        <Grid item xs={12} md={4}>
          <Card>
            <CardContent>
              <Typography color="textSecondary" gutterBottom>
                Overall Performance
              </Typography>
              <Typography variant="h4">
                {analytics ? `${analytics.overall_performance}%` : '0%'}
              </Typography>
            </CardContent>
          </Card>
        </Grid>
        
        {/* Total Quizzes Card */}
        <Grid item xs={12} md={4}>
          <Card>
            <CardContent>
              <Typography color="textSecondary" gutterBottom>
                Quizzes Taken
              </Typography>
              <Typography variant="h4">
                {results.length}
              </Typography>
            </CardContent>
          </Card>
        </Grid>
        
        {/* Total Points Card */}
        <Grid item xs={12} md={4}>
          <Card>
            <CardContent>
              <Typography color="textSecondary" gutterBottom>
                Total Points Earned
              </Typography>
              <Typography variant="h4">
                {results.reduce((sum, result) => sum + (result.points_earned || 0), 0)}
              </Typography>
            </CardContent>
          </Card>
        </Grid>

        {/* Skill Gap Analysis Chart */}
        {analytics && analytics.skill_gaps.length > 0 && (
          <Grid item xs={12} md={6}>
            <Card>
              <CardContent>
                <Typography variant="h6" gutterBottom>
                  Skill Gap Analysis
                </Typography>
                <Box sx={{ height: 300 }}>
                  <Bar data={chartData} options={chartOptions} />
                </Box>
              </CardContent>
            </Card>
          </Grid>
        )}

        {/* Recent Results Table */}
        <Grid item xs={12} md={analytics && analytics.skill_gaps.length > 0 ? 6 : 12}>
          <Card>
            <CardContent>
              <Typography variant="h6" gutterBottom>
                Recent Quiz Results
              </Typography>
              <Box sx={{ height: 400, width: '100%' }}>
                <DataGrid
                  rows={rows}
                  columns={columns}
                  pageSize={5}
                  rowsPerPageOptions={[5, 10]}
                  components={{ Toolbar: GridToolbar }}
                  disableSelectionOnClick
                />
              </Box>
            </CardContent>
          </Card>
        </Grid>
      </Grid>
    </Container>
  );
};

export default StudentDashboard;


