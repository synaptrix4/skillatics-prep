import React, { useState, useEffect } from 'react';
import {
  Box,
  Card,
  CardContent,
  Typography,
  Grid,
  CircularProgress,
  Alert,
  Chip,
  LinearProgress,
  Button,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Paper
} from '@mui/material';
import {
  HealthAndSafety,
  Refresh,
  TrendingUp,
  People,
  Quiz,
  Assessment
} from '@mui/icons-material';
import authAxios from '../api/authAxios';

const SystemHealth = () => {
  const [healthData, setHealthData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    fetchHealthData();
    // Set up polling for health data
    const interval = setInterval(fetchHealthData, 60000); // Every minute
    return () => clearInterval(interval);
  }, []);

  const fetchHealthData = async () => {
    try {
      setLoading(true);
      const response = await authAxios.get('/api/system/health');
      setHealthData(response.data);
    } catch (error) {
      setError(error.response?.data?.error || 'Failed to fetch health data');
    } finally {
      setLoading(false);
    }
  };

  const getStatusColor = (status) => {
    switch (status) {
      case 'healthy': return 'success';
      case 'warning': return 'warning';
      case 'error': return 'error';
      default: return 'default';
    }
  };

  const getStatusIcon = (status) => {
    switch (status) {
      case 'healthy': return <HealthAndSafety color="success" />;
      case 'warning': return <HealthAndSafety color="warning" />;
      case 'error': return <HealthAndSafety color="error" />;
      default: return <HealthAndSafety />;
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

  if (!healthData) {
    return (
      <Alert severity="warning" sx={{ mt: 2 }}>
        No health data available
      </Alert>
    );
  }

  const metrics = healthData.metrics;

  return (
    <Box>
      <Box display="flex" justifyContent="space-between" alignItems="center" mb={3}>
        <Typography variant="h4">
          System Health Monitor
        </Typography>
        <Button
          variant="outlined"
          startIcon={<Refresh />}
          onClick={fetchHealthData}
          disabled={loading}
        >
          Refresh
        </Button>
      </Box>

      {/* Status Overview */}
      <Card sx={{ mb: 3 }}>
        <CardContent>
          <Box display="flex" alignItems="center" gap={2} mb={2}>
            {getStatusIcon(healthData.status)}
            <Typography variant="h6">
              System Status: {healthData.status.toUpperCase()}
            </Typography>
            <Chip
              label={healthData.status}
              color={getStatusColor(healthData.status)}
              variant="outlined"
            />
          </Box>
          <Typography variant="body2" color="textSecondary">
            Last updated: {new Date(healthData.timestamp).toLocaleString()}
          </Typography>
        </CardContent>
      </Card>

      {/* Metrics Cards */}
      <Grid container spacing={3} sx={{ mb: 3 }}>
        <Grid item xs={12} md={3}>
          <Card>
            <CardContent>
              <Box display="flex" alignItems="center" gap={2}>
                <People color="primary" />
                <Box>
                  <Typography color="textSecondary" gutterBottom>
                    Total Users
                  </Typography>
                  <Typography variant="h4">
                    {metrics.total_users}
                  </Typography>
                </Box>
              </Box>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} md={3}>
          <Card>
            <CardContent>
              <Box display="flex" alignItems="center" gap={2}>
                <Quiz color="secondary" />
                <Box>
                  <Typography color="textSecondary" gutterBottom>
                    Total Questions
                  </Typography>
                  <Typography variant="h4">
                    {metrics.total_questions}
                  </Typography>
                </Box>
              </Box>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} md={3}>
          <Card>
            <CardContent>
              <Box display="flex" alignItems="center" gap={2}>
                <Assessment color="info" />
                <Box>
                  <Typography color="textSecondary" gutterBottom>
                    Total Results
                  </Typography>
                  <Typography variant="h4">
                    {metrics.total_results}
                  </Typography>
                </Box>
              </Box>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} md={3}>
          <Card>
            <CardContent>
              <Box display="flex" alignItems="center" gap={2}>
                <TrendingUp color="success" />
                <Box>
                  <Typography color="textSecondary" gutterBottom>
                    Activity (24h)
                  </Typography>
                  <Typography variant="h4">
                    {metrics.recent_activity_24h}
                  </Typography>
                </Box>
              </Box>
            </CardContent>
          </Card>
        </Grid>
      </Grid>

      {/* Cache Status */}
      <Card>
        <CardContent>
          <Typography variant="h6" gutterBottom>
            Cache Status
          </Typography>
          <TableContainer component={Paper}>
            <Table>
              <TableHead>
                <TableRow>
                  <TableCell>Cache Key</TableCell>
                  <TableCell>Status</TableCell>
                </TableRow>
              </TableHead>
              <TableBody>
                {metrics.cache_status.cache_keys.map((key, index) => (
                  <TableRow key={index}>
                    <TableCell>{key}</TableCell>
                    <TableCell>
                      <Chip
                        label="Active"
                        color="success"
                        size="small"
                      />
                    </TableCell>
                  </TableRow>
                ))}
                {metrics.cache_status.cache_keys.length === 0 && (
                  <TableRow>
                    <TableCell colSpan={2} align="center">
                      No cached data
                    </TableCell>
                  </TableRow>
                )}
              </TableBody>
            </Table>
          </TableContainer>
        </CardContent>
      </Card>
    </Box>
  );
};

export default SystemHealth;

