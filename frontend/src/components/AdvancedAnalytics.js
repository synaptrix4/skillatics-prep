import React, { useState, useEffect } from 'react';
import {
  Box,
  Card,
  CardContent,
  Typography,
  Grid,
  CircularProgress,
  Alert,
  Tabs,
  Tab,
  Chip,
  LinearProgress
} from '@mui/material';
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  BarElement,
  LineElement,
  PointElement,
  Title,
  Tooltip,
  Legend,
} from 'chart.js';
import { Bar, Line } from 'react-chartjs-2';
import authAxios from '../api/authAxios';

ChartJS.register(
  CategoryScale,
  LinearScale,
  BarElement,
  LineElement,
  PointElement,
  Title,
  Tooltip,
  Legend
);

const AdvancedAnalytics = () => {
  const [analytics, setAnalytics] = useState(null);
  const [insights, setInsights] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [tabValue, setTabValue] = useState(0);

  useEffect(() => {
    fetchAnalytics();
  }, []);

  const fetchAnalytics = async () => {
    try {
      setLoading(true);
      const [analyticsResponse, insightsResponse] = await Promise.all([
        authAxios.get('/api/dashboard/analytics'),
        authAxios.get('/api/analytics/performance-insights')
      ]);
      
      setAnalytics(analyticsResponse.data);
      setInsights(insightsResponse.data.insights);
    } catch (error) {
      setError(error.response?.data?.error || 'Failed to fetch analytics');
    } finally {
      setLoading(false);
    }
  };

  const handleTabChange = (event, newValue) => {
    setTabValue(newValue);
  };

  const skillGapData = analytics ? {
    labels: analytics.skill_gaps.map(gap => gap.topic),
    datasets: [
      {
        label: 'Performance %',
        data: analytics.skill_gaps.map(gap => gap.percentage),
        backgroundColor: analytics.skill_gaps.map(gap => 
          gap.percentage >= 80 ? 'rgba(76, 175, 80, 0.2)' :
          gap.percentage >= 60 ? 'rgba(255, 193, 7, 0.2)' :
          'rgba(244, 67, 54, 0.2)'
        ),
        borderColor: analytics.skill_gaps.map(gap => 
          gap.percentage >= 80 ? 'rgba(76, 175, 80, 1)' :
          gap.percentage >= 60 ? 'rgba(255, 193, 7, 1)' :
          'rgba(244, 67, 54, 1)'
        ),
        borderWidth: 1,
      },
    ],
  } : null;

  const improvementTrendData = analytics?.improvement_trend ? {
    labels: analytics.improvement_trend.map(trend => 
      new Date(trend.date).toLocaleDateString()
    ),
    datasets: [
      {
        label: 'Performance Trend',
        data: analytics.improvement_trend.map(trend => trend.performance),
        borderColor: 'rgba(54, 162, 235, 1)',
        backgroundColor: 'rgba(54, 162, 235, 0.2)',
        tension: 0.4,
      },
    ],
  } : null;

  const chartOptions = {
    responsive: true,
    plugins: {
      legend: {
        position: 'top',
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
      <Alert severity="error" sx={{ mt: 2 }}>
        {error}
      </Alert>
    );
  }

  return (
    <Box>
      <Typography variant="h4" gutterBottom>
        Advanced Analytics
      </Typography>

      <Box sx={{ borderBottom: 1, borderColor: 'divider', mb: 3 }}>
        <Tabs value={tabValue} onChange={handleTabChange}>
          <Tab label="Skill Analysis" />
          <Tab label="Performance Trends" />
          <Tab label="Insights" />
        </Tabs>
      </Box>

      {tabValue === 0 && (
        <Grid container spacing={3}>
          <Grid item xs={12} md={8}>
            <Card>
              <CardContent>
                <Typography variant="h6" gutterBottom>
                  Skill Gap Analysis
                </Typography>
                {skillGapData && (
                  <Box sx={{ height: 400 }}>
                    <Bar data={skillGapData} options={chartOptions} />
                  </Box>
                )}
              </CardContent>
            </Card>
          </Grid>
          
          <Grid item xs={12} md={4}>
            <Card>
              <CardContent>
                <Typography variant="h6" gutterBottom>
                  Skill Summary
                </Typography>
                {analytics?.skill_gaps.map((gap, index) => (
                  <Box key={index} sx={{ mb: 2 }}>
                    <Box display="flex" justifyContent="space-between" alignItems="center" mb={1}>
                      <Typography variant="body2">{gap.topic}</Typography>
                      <Chip
                        label={`${gap.percentage}%`}
                        color={gap.percentage >= 80 ? 'success' : gap.percentage >= 60 ? 'warning' : 'error'}
                        size="small"
                      />
                    </Box>
                    <LinearProgress
                      variant="determinate"
                      value={gap.percentage}
                      color={gap.percentage >= 80 ? 'success' : gap.percentage >= 60 ? 'warning' : 'error'}
                    />
                    <Typography variant="caption" color="textSecondary">
                      {gap.questions_attempted} questions attempted
                    </Typography>
                  </Box>
                ))}
              </CardContent>
            </Card>
          </Grid>
        </Grid>
      )}

      {tabValue === 1 && (
        <Grid container spacing={3}>
          <Grid item xs={12}>
            <Card>
              <CardContent>
                <Typography variant="h6" gutterBottom>
                  Performance Improvement Trend
                </Typography>
                {improvementTrendData ? (
                  <Box sx={{ height: 400 }}>
                    <Line data={improvementTrendData} options={chartOptions} />
                  </Box>
                ) : (
                  <Typography color="textSecondary" align="center">
                    Not enough data to show trends
                  </Typography>
                )}
              </CardContent>
            </Card>
          </Grid>
        </Grid>
      )}

      {tabValue === 2 && (
        <Grid container spacing={3}>
          <Grid item xs={12}>
            <Card>
              <CardContent>
                <Typography variant="h6" gutterBottom>
                  Performance Insights
                </Typography>
                {insights.length > 0 ? (
                  <Box>
                    {insights.map((insight, index) => (
                      <Card key={index} sx={{ mb: 2, p: 2 }}>
                        <Typography variant="subtitle1" gutterBottom>
                          {insight.type === 'topic_difficulty' && `${insight.topic} - Difficulty ${insight.difficulty}`}
                          {insight.type === 'performance_trend' && 'Performance Trend'}
                        </Typography>
                        <Typography variant="body2" color="textSecondary">
                          {insight.type === 'topic_difficulty' && 
                            `Success rate: ${insight.success_rate}% (${insight.sample_size} attempts)`}
                          {insight.type === 'performance_trend' && 
                            `Trend: ${insight.trend_direction} by ${insight.trend_percentage}%`}
                        </Typography>
                      </Card>
                    ))}
                  </Box>
                ) : (
                  <Typography color="textSecondary" align="center">
                    No insights available yet
                  </Typography>
                )}
              </CardContent>
            </Card>
          </Grid>
        </Grid>
      )}
    </Box>
  );
};

export default AdvancedAnalytics;

