import React, { useState } from 'react';
import {
  Box,
  Card,
  CardContent,
  Typography,
  Button,
  Alert,
  CircularProgress,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
  Grid,
  Chip
} from '@mui/material';
import {
  Download,
  FileDownload,
  Assessment,
  People
} from '@mui/icons-material';
import authAxios from '../api/authAxios';

const DataExport = () => {
  const [exportType, setExportType] = useState('student-data');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [success, setSuccess] = useState('');
  const [exportData, setExportData] = useState(null);

  const exportTypes = [
    {
      value: 'student-data',
      label: 'Student Performance Data',
      description: 'Export all student quiz results and performance metrics',
      icon: <People />
    },
    {
      value: 'analytics',
      label: 'Analytics Data',
      description: 'Export comprehensive analytics and insights',
      icon: <Assessment />
    }
  ];

  const handleExport = async () => {
    try {
      setLoading(true);
      setError('');
      setSuccess('');
      
      let response;
      if (exportType === 'student-data') {
        response = await authAxios.get('/api/export/student-data');
      } else {
        response = await authAxios.get('/api/analytics/performance-insights');
      }
      
      setExportData(response.data);
      setSuccess('Data exported successfully!');
      
      // Trigger download
      downloadData(response.data, exportType);
      
    } catch (error) {
      setError(error.response?.data?.error || 'Failed to export data');
    } finally {
      setLoading(false);
    }
  };

  const downloadData = (data, type) => {
    const dataStr = JSON.stringify(data, null, 2);
    const dataBlob = new Blob([dataStr], { type: 'application/json' });
    const url = URL.createObjectURL(dataBlob);
    
    const link = document.createElement('a');
    link.href = url;
    link.download = `${type}-export-${new Date().toISOString().split('T')[0]}.json`;
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
    URL.revokeObjectURL(url);
  };

  const downloadCSV = () => {
    if (!exportData || !exportData.export_data) return;
    
    const headers = ['Student Email', 'Score', 'Total Questions', 'Percentage', 'Points Earned', 'Date Taken'];
    const csvContent = [
      headers.join(','),
      ...exportData.export_data.map(row => [
        row.student_email,
        row.score,
        row.total_questions,
        row.percentage,
        row.points_earned,
        row.date_taken
      ].join(','))
    ].join('\n');
    
    const blob = new Blob([csvContent], { type: 'text/csv' });
    const url = URL.createObjectURL(blob);
    
    const link = document.createElement('a');
    link.href = url;
    link.download = `student-data-export-${new Date().toISOString().split('T')[0]}.csv`;
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
    URL.revokeObjectURL(url);
  };

  return (
    <Box>
      <Typography variant="h4" gutterBottom>
        Data Export
      </Typography>
      
      <Typography variant="body1" color="textSecondary" paragraph>
        Export system data for reporting and analysis purposes.
      </Typography>

      <Grid container spacing={3}>
        <Grid item xs={12} md={8}>
          <Card>
            <CardContent>
              <Typography variant="h6" gutterBottom>
                Export Options
              </Typography>
              
              <FormControl fullWidth margin="normal">
                <InputLabel>Export Type</InputLabel>
                <Select
                  value={exportType}
                  label="Export Type"
                  onChange={(e) => setExportType(e.target.value)}
                >
                  {exportTypes.map((type) => (
                    <MenuItem key={type.value} value={type.value}>
                      <Box display="flex" alignItems="center" gap={2}>
                        {type.icon}
                        <Box>
                          <Typography variant="body1">{type.label}</Typography>
                          <Typography variant="caption" color="textSecondary">
                            {type.description}
                          </Typography>
                        </Box>
                      </Box>
                    </MenuItem>
                  ))}
                </Select>
              </FormControl>
              
              <Box mt={3}>
                <Button
                  variant="contained"
                  startIcon={loading ? <CircularProgress size={20} /> : <Download />}
                  onClick={handleExport}
                  disabled={loading}
                  fullWidth
                >
                  {loading ? 'Exporting...' : 'Export Data'}
                </Button>
              </Box>
              
              {error && (
                <Alert severity="error" sx={{ mt: 2 }}>
                  {error}
                </Alert>
              )}
              
              {success && (
                <Alert severity="success" sx={{ mt: 2 }}>
                  {success}
                </Alert>
              )}
            </CardContent>
          </Card>
        </Grid>
        
        <Grid item xs={12} md={4}>
          <Card>
            <CardContent>
              <Typography variant="h6" gutterBottom>
                Export Status
              </Typography>
              
              {exportData && (
                <Box>
                  <Typography variant="body2" color="textSecondary" gutterBottom>
                    Last Export: {new Date().toLocaleString()}
                  </Typography>
                  
                  {exportData.total_records && (
                    <Typography variant="body2" color="textSecondary" gutterBottom>
                      Records: {exportData.total_records}
                    </Typography>
                  )}
                  
                  <Box mt={2}>
                    <Button
                      variant="outlined"
                      startIcon={<FileDownload />}
                      onClick={downloadCSV}
                      fullWidth
                    >
                      Download as CSV
                    </Button>
                  </Box>
                </Box>
              )}
            </CardContent>
          </Card>
        </Grid>
      </Grid>
    </Box>
  );
};

export default DataExport;

