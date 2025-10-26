import React from 'react';
import { Container, Typography } from '@mui/material';
import Quiz from '../components/Quiz';
import Proctoring from '../components/Proctoring';

const QuizPage = () => {
  return (
    <Container maxWidth="md">
      <Typography variant="h4" gutterBottom>
        Take Quiz
      </Typography>
      
      <Proctoring />
      <Quiz />
    </Container>
  );
};

export default QuizPage;


