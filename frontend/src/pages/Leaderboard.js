import React, { useState, useEffect } from 'react';
import {
  Box,
  Container,
  Typography,
  Card,
  CardContent,
  List,
  ListItem,
  ListItemText,
  ListItemIcon,
  Avatar,
  CircularProgress,
  Alert,
  Chip
} from '@mui/material';
import {
  EmojiEvents,
  Person,
  School,
  AdminPanelSettings
} from '@mui/icons-material';
import authAxios from '../api/authAxios';

const Leaderboard = () => {
  const [leaderboard, setLeaderboard] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    fetchLeaderboard();
  }, []);

  const fetchLeaderboard = async () => {
    try {
      setLoading(true);
      const response = await authAxios.get('/api/leaderboard');
      setLeaderboard(response.data);
    } catch (error) {
      setError(error.response?.data?.error || 'Failed to fetch leaderboard');
    } finally {
      setLoading(false);
    }
  };

  const getRoleIcon = (role) => {
    switch (role) {
      case 'admin':
        return <AdminPanelSettings />;
      case 'tpo':
        return <School />;
      default:
        return <Person />;
    }
  };

  const getRoleColor = (role) => {
    switch (role) {
      case 'admin':
        return 'error';
      case 'tpo':
        return 'primary';
      default:
        return 'default';
    }
  };

  const getRankIcon = (index) => {
    switch (index) {
      case 0:
        return <EmojiEvents sx={{ color: '#FFD700' }} />;
      case 1:
        return <EmojiEvents sx={{ color: '#C0C0C0' }} />;
      case 2:
        return <EmojiEvents sx={{ color: '#CD7F32' }} />;
      default:
        return null;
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
      <Container maxWidth="md">
        <Alert severity="error" sx={{ mt: 2 }}>
          {error}
        </Alert>
      </Container>
    );
  }

  return (
    <Container maxWidth="md">
      <Typography variant="h4" gutterBottom align="center">
        🏆 Leaderboard
      </Typography>
      
      <Typography variant="subtitle1" align="center" color="textSecondary" gutterBottom>
        Top performers based on points earned
      </Typography>

      <Card>
        <CardContent>
          <List>
            {leaderboard.map((user, index) => (
              <ListItem
                key={index}
                sx={{
                  backgroundColor: index < 3 ? '#f5f5f5' : 'transparent',
                  borderRadius: 1,
                  mb: 1
                }}
              >
                <ListItemIcon>
                  <Avatar
                    sx={{
                      backgroundColor: index < 3 ? 'primary.main' : 'grey.400',
                      width: 40,
                      height: 40
                    }}
                  >
                    {index + 1}
                  </Avatar>
                </ListItemIcon>
                
                <ListItemText
                  primary={
                    <Box display="flex" alignItems="center" gap={1}>
                      {getRankIcon(index)}
                      <Typography variant="h6">
                        {user.email}
                      </Typography>
                      <Chip
                        icon={getRoleIcon(user.role)}
                        label={user.role.toUpperCase()}
                        color={getRoleColor(user.role)}
                        size="small"
                      />
                    </Box>
                  }
                  secondary={
                    <Typography variant="h5" color="primary">
                      {user.points} points
                    </Typography>
                  }
                />
              </ListItem>
            ))}
          </List>
        </CardContent>
      </Card>

      {leaderboard.length === 0 && (
        <Alert severity="info" sx={{ mt: 2 }}>
          No users found. Start taking quizzes to appear on the leaderboard!
        </Alert>
      )}
    </Container>
  );
};

export default Leaderboard;


