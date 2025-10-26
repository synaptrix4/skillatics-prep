import React, { useState, useEffect } from 'react';
import {
  Box,
  Card,
  CardContent,
  Typography,
  Button,
  Radio,
  RadioGroup,
  FormControlLabel,
  FormControl,
  FormLabel,
  CircularProgress,
  Alert,
  LinearProgress
} from '@mui/material';
import authAxios from '../api/authAxios';

const Quiz = () => {
  const [questions, setQuestions] = useState([]);
  const [currentQuestionIndex, setCurrentQuestionIndex] = useState(0);
  const [answers, setAnswers] = useState([]);
  const [selectedAnswer, setSelectedAnswer] = useState(null);
  const [isSubmitted, setIsSubmitted] = useState(false);
  const [score, setScore] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    startQuiz();
  }, []);

  const startQuiz = async () => {
    try {
      setLoading(true);
      const response = await authAxios.get('/api/quiz/start?type=adaptive');
      const data = response.data;
      setQuestions(data.questions);
      setLoading(false);
    } catch (error) {
      setError(error.response?.data?.error || 'Failed to start quiz');
      setLoading(false);
    }
  };

  const handleAnswerSelect = (event) => {
    setSelectedAnswer(parseInt(event.target.value));
  };

  const handleNext = () => {
    if (selectedAnswer !== null) {
      const currentQuestion = questions[currentQuestionIndex];
      const newAnswer = {
        question_id: currentQuestion._id,
        answerIndex: selectedAnswer
      };
      
      setAnswers([...answers, newAnswer]);
      
      if (currentQuestionIndex < questions.length - 1) {
        setCurrentQuestionIndex(currentQuestionIndex + 1);
        setSelectedAnswer(null);
      } else {
        // This was the last question, submit the quiz
        submitQuiz([...answers, newAnswer]);
      }
    }
  };

  const submitQuiz = async (finalAnswers) => {
    try {
      const response = await authAxios.post('/api/quiz/submit', {
        answers: finalAnswers
      });
      setScore(response.data);
      setIsSubmitted(true);
    } catch (error) {
      setError(error.response?.data?.error || 'Failed to submit quiz');
    }
  };

  const restartQuiz = () => {
    setQuestions([]);
    setCurrentQuestionIndex(0);
    setAnswers([]);
    setSelectedAnswer(null);
    setIsSubmitted(false);
    setScore(null);
    setError('');
    startQuiz();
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
      <Box>
        <Alert severity="error" sx={{ mb: 2 }}>
          {error}
        </Alert>
        <Button variant="contained" onClick={restartQuiz}>
          Try Again
        </Button>
      </Box>
    );
  }

  if (isSubmitted && score) {
    return (
      <Card>
        <CardContent>
          <Typography variant="h4" gutterBottom align="center">
            Quiz Completed!
          </Typography>
          <Typography variant="h6" gutterBottom align="center">
            Your Score: {score.score} out of {score.total}
          </Typography>
          <Typography variant="h6" gutterBottom align="center">
            Percentage: {Math.round((score.score / score.total) * 100)}%
          </Typography>
          <Typography variant="h6" gutterBottom align="center">
            Points Earned: {score.points_earned}
          </Typography>
          <Box textAlign="center" mt={2}>
            <Button variant="contained" onClick={restartQuiz}>
              Take Another Quiz
            </Button>
          </Box>
        </CardContent>
      </Card>
    );
  }

  if (questions.length === 0) {
    return (
      <Card>
        <CardContent>
          <Typography variant="h6" align="center">
            No questions available
          </Typography>
          <Typography align="center">
            Please ask an admin to add some questions first.
          </Typography>
        </CardContent>
      </Card>
    );
  }

  const currentQuestion = questions[currentQuestionIndex];
  const isLastQuestion = currentQuestionIndex === questions.length - 1;
  const progress = ((currentQuestionIndex + 1) / questions.length) * 100;

  return (
    <Card>
      <CardContent>
        <Box mb={2}>
          <Typography variant="h6" gutterBottom>
            Question {currentQuestionIndex + 1} of {questions.length}
          </Typography>
          <LinearProgress variant="determinate" value={progress} sx={{ mb: 2 }} />
          <Typography variant="body2" color="textSecondary">
            Topic: {currentQuestion.topic} | Difficulty: {currentQuestion.difficulty}
          </Typography>
        </Box>
        
        <Typography variant="h5" gutterBottom>
          {currentQuestion.questionText}
        </Typography>
        
        <FormControl component="fieldset" sx={{ mt: 2 }}>
          <FormLabel component="legend">Choose your answer:</FormLabel>
          <RadioGroup
            value={selectedAnswer}
            onChange={handleAnswerSelect}
          >
            {currentQuestion.options.map((option, index) => (
              <FormControlLabel
                key={index}
                value={index}
                control={<Radio />}
                label={option}
              />
            ))}
          </RadioGroup>
        </FormControl>
        
        <Box mt={3} textAlign="center">
          <Button 
            variant="contained" 
            onClick={handleNext} 
            disabled={selectedAnswer === null}
            size="large"
          >
            {isLastQuestion ? 'Submit Quiz' : 'Next Question'}
          </Button>
        </Box>
      </CardContent>
    </Card>
  );
};

export default Quiz;