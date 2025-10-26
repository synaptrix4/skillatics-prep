import React, { useState, useEffect, useRef } from 'react';
import {
  Box,
  Card,
  CardContent,
  Typography,
  Chip,
  Alert
} from '@mui/material';
import {
  Security,
  CheckCircle,
  Warning
} from '@mui/icons-material';
import Webcam from 'react-webcam';
import authAxios from '../api/authAxios';

const Proctoring = () => {
  const [isActive, setIsActive] = useState(false);
  const [status, setStatus] = useState('ok');
  const [lastCheck, setLastCheck] = useState(null);
  const [error, setError] = useState('');
  const webcamRef = useRef(null);
  const intervalRef = useRef(null);

  useEffect(() => {
    return () => {
      if (intervalRef.current) {
        clearInterval(intervalRef.current);
      }
    };
  }, []);

  const startProctoring = () => {
    setIsActive(true);
    setError('');
    
    // Send frame every 5 seconds
    intervalRef.current = setInterval(() => {
      captureAndValidateFrame();
    }, 5000);
  };

  const stopProctoring = () => {
    setIsActive(false);
    if (intervalRef.current) {
      clearInterval(intervalRef.current);
      intervalRef.current = null;
    }
  };

  const captureAndValidateFrame = async () => {
    try {
      if (webcamRef.current) {
        const imageSrc = webcamRef.current.getScreenshot();
        if (imageSrc) {
          const response = await authAxios.post('/api/proctor/validate-frame', {
            image: imageSrc
          });
          
          setStatus(response.data.flag);
          setLastCheck(new Date());
        }
      }
    } catch (error) {
      console.error('Proctoring error:', error);
      setError('Proctoring validation failed');
      setStatus('error');
    }
  };

  const getStatusColor = () => {
    switch (status) {
      case 'ok': return 'success';
      case 'warning': return 'warning';
      case 'error': return 'error';
      default: return 'default';
    }
  };

  const getStatusIcon = () => {
    switch (status) {
      case 'ok': return <CheckCircle />;
      case 'warning': return <Warning />;
      case 'error': return <Warning />;
      default: return <Security />;
    }
  };

  return (
    <Card sx={{ mb: 2 }}>
      <CardContent>
        <Box display="flex" alignItems="center" justifyContent="space-between" mb={2}>
          <Typography variant="h6">
            <Security sx={{ mr: 1, verticalAlign: 'middle' }} />
            Proctoring System
          </Typography>
          <Chip
            icon={getStatusIcon()}
            label={`Status: ${status.toUpperCase()}`}
            color={getStatusColor()}
            variant={isActive ? 'filled' : 'outlined'}
          />
        </Box>

        {error && (
          <Alert severity="error" sx={{ mb: 2 }}>
            {error}
          </Alert>
        )}

        <Box display="flex" alignItems="center" gap={2}>
          <Box sx={{ width: 150, height: 100 }}>
            <Webcam
              ref={webcamRef}
              audio={false}
              width={150}
              height={100}
              screenshotFormat="image/jpeg"
            />
          </Box>
          
          <Box>
            <Typography variant="body2" color="textSecondary">
              {isActive ? 'Proctoring Active' : 'Proctoring Inactive'}
            </Typography>
            {lastCheck && (
              <Typography variant="caption" color="textSecondary">
                Last check: {lastCheck.toLocaleTimeString()}
              </Typography>
            )}
          </Box>
        </Box>

        <Box mt={2}>
          <Typography variant="body2" color="textSecondary">
            The proctoring system monitors your exam environment to ensure academic integrity.
            Your webcam will capture frames periodically for validation.
          </Typography>
        </Box>
      </CardContent>
    </Card>
  );
};

export default Proctoring;


