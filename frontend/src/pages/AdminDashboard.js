import React, { useState, useEffect } from 'react';
import {
  Box,
  Container,
  Typography,
  Button,
  Dialog,
  DialogTitle,
  DialogContent,
  DialogActions,
  TextField,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
  Alert,
  CircularProgress
} from '@mui/material';
import {
  DataGrid,
  GridToolbar
} from '@mui/x-data-grid';
import { Add as AddIcon } from '@mui/icons-material';
import authAxios from '../api/authAxios';

const AdminDashboard = () => {
  const [questions, setQuestions] = useState([]);
  const [open, setOpen] = useState(false);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [success, setSuccess] = useState('');
  
  // Form state
  const [questionText, setQuestionText] = useState('');
  const [options, setOptions] = useState(['', '', '', '']);
  const [correctAnswerIndex, setCorrectAnswerIndex] = useState(0);
  const [topic, setTopic] = useState('General');
  const [difficulty, setDifficulty] = useState(1);

  useEffect(() => {
    fetchQuestions();
  }, []);

  const fetchQuestions = async () => {
    try {
      setLoading(true);
      const response = await authAxios.get('/api/questions');
      setQuestions(response.data);
    } catch (error) {
      setError(error.response?.data?.error || 'Failed to fetch questions');
    } finally {
      setLoading(false);
    }
  };

  const handleOptionChange = (index, value) => {
    const newOptions = [...options];
    newOptions[index] = value;
    setOptions(newOptions);
  };

  const handleSubmit = async () => {
    try {
      await authAxios.post('/api/questions', {
        questionText,
        options,
        correctAnswerIndex: parseInt(correctAnswerIndex),
        topic,
        difficulty
      });
      
      setSuccess('Question added successfully');
      setOpen(false);
      resetForm();
      fetchQuestions();
    } catch (error) {
      setError(error.response?.data?.error || 'Failed to add question');
    }
  };

  const resetForm = () => {
    setQuestionText('');
    setOptions(['', '', '', '']);
    setCorrectAnswerIndex(0);
    setTopic('General');
    setDifficulty(1);
  };

  const columns = [
    { field: '_id', headerName: 'ID', width: 90 },
    { field: 'questionText', headerName: 'Question', width: 400 },
    { field: 'topic', headerName: 'Topic', width: 120 },
    { field: 'difficulty', headerName: 'Difficulty', width: 100 },
    { field: 'correctAnswerIndex', headerName: 'Correct Answer', width: 130 }
  ];

  if (loading) {
    return (
      <Box display="flex" justifyContent="center" alignItems="center" minHeight="50vh">
        <CircularProgress />
      </Box>
    );
  }

  return (
    <Container maxWidth="lg">
      {error && (
        <Alert severity="error" sx={{ mb: 2 }} onClose={() => setError('')}>
          {error}
          <br />
          Make sure the backend server is running on http://localhost:5000
        </Alert>
      )}
      <Box display="flex" justifyContent="space-between" alignItems="center" mb={3}>
        <Typography variant="h4">
          Admin Dashboard
        </Typography>
        <Button
          variant="contained"
          startIcon={<AddIcon />}
          onClick={() => setOpen(true)}
        >
          Add Question
        </Button>
      </Box>

      {success && (
        <Alert severity="success" sx={{ mb: 2 }} onClose={() => setSuccess('')}>
          {success}
        </Alert>
      )}
      
      {questions.length === 0 && !error && (
        <Alert severity="info" sx={{ mb: 2 }}>
          No questions in the database yet. Click "Add Question" to create your first quiz question.
        </Alert>
      )}

      <Box sx={{ height: 600, width: '100%' }}>
        <DataGrid
          rows={questions}
          columns={columns}
          pageSize={10}
          rowsPerPageOptions={[10, 25, 50]}
          components={{ Toolbar: GridToolbar }}
          disableSelectionOnClick
          getRowId={(row) => row._id}
        />
      </Box>

      {/* Add Question Dialog */}
      <Dialog open={open} onClose={() => setOpen(false)} maxWidth="md" fullWidth>
        <DialogTitle>Add New Question</DialogTitle>
        <DialogContent>
          <Box sx={{ pt: 1 }}>
            <FormControl fullWidth margin="normal">
              <InputLabel>Topic</InputLabel>
              <Select
                value={topic}
                label="Topic"
                onChange={(e) => setTopic(e.target.value)}
              >
                <MenuItem value="General">General</MenuItem>
                <MenuItem value="Mathematics">Mathematics</MenuItem>
                <MenuItem value="Programming">Programming</MenuItem>
                <MenuItem value="Science">Science</MenuItem>
                <MenuItem value="Aptitude">Aptitude</MenuItem>
              </Select>
            </FormControl>

            <TextField
              fullWidth
              margin="normal"
              label="Question Text"
              multiline
              rows={3}
              value={questionText}
              onChange={(e) => setQuestionText(e.target.value)}
            />

            {options.map((option, index) => (
              <TextField
                key={index}
                fullWidth
                margin="normal"
                label={`Option ${index + 1}`}
                value={option}
                onChange={(e) => handleOptionChange(index, e.target.value)}
              />
            ))}

            <FormControl fullWidth margin="normal">
              <InputLabel>Correct Answer</InputLabel>
              <Select
                value={correctAnswerIndex}
                label="Correct Answer"
                onChange={(e) => setCorrectAnswerIndex(e.target.value)}
              >
                {options.map((_, index) => (
                  <MenuItem key={index} value={index}>
                    Option {index + 1}
                  </MenuItem>
                ))}
              </Select>
            </FormControl>

            <FormControl fullWidth margin="normal">
              <InputLabel>Difficulty</InputLabel>
              <Select
                value={difficulty}
                label="Difficulty"
                onChange={(e) => setDifficulty(e.target.value)}
              >
                <MenuItem value={1}>Easy (1)</MenuItem>
                <MenuItem value={2}>Medium (2)</MenuItem>
                <MenuItem value={3}>Hard (3)</MenuItem>
              </Select>
            </FormControl>
          </Box>
        </DialogContent>
        <DialogActions>
          <Button onClick={() => setOpen(false)}>Cancel</Button>
          <Button onClick={handleSubmit} variant="contained">Add Question</Button>
        </DialogActions>
      </Dialog>
    </Container>
  );
};

export default AdminDashboard;


