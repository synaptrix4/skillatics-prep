import React, { useState } from 'react';
// --- CRITICAL SECTION ---
// 1. Make sure you are importing authAxios, NOT plain axios
import authAxios from '../api/authAxios'; 

function AdminDashboard() {
  const [questionText, setQuestionText] = useState('');
  const [options, setOptions] = useState(['', '', '', '']); // 4 options
  const [correctAnswerIndex, setCorrectAnswerIndex] = useState(0);
  const [topic, setTopic] = useState('Aptitude');
  const [message, setMessage] = useState('');

  const handleOptionChange = (index, value) => {
    const newOptions = [...options];
    newOptions[index] = value;
    setOptions(newOptions);
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      // 2. Make sure you are using authAxios here
      const response = await authAxios.post('/api/questions', {
        questionText,
        options,
        correctAnswerIndex: parseInt(correctAnswerIndex), 
        topic
      });
      setMessage(response.data.message);
      // Clear form
      setQuestionText('');
      setOptions(['', '', '', '']);
    } catch (error) {
      // This is where the 422 error is caught
      setMessage(error.response.data.error || 'Failed to add question');
    }
  };

  return (
    <div>
      <h2>Admin - Add New Question</h2>
      <form onSubmit={handleSubmit}>
        <div>
          <label>Topic:</label>
          <input type="text" value={topic} onChange={(e) => setTopic(e.target.value)} />
        </div>
        <div>
          <label>Question Text:</label>
          <textarea 
            value={questionText} 
            onChange={(e) => setQuestionText(e.target.value)}
          />
        </div>
        {options.map((option, index) => (
          <div key={index}>
            <label>Option {index + 1}:</label>
            <input 
              type="text" 
              value={option}
              onChange={(e) => handleOptionChange(index, e.target.value)}
            />
          </div>
        ))}
        <div>
          <label>Correct Answer (0-3):</label>
          <input 
            type="number" 
            value={correctAnswerIndex}
            onChange={(e) => setCorrectAnswerIndex(e.target.value)}
          />
        </div>
        <button type="submit">Add Question</button>
      </form>
      {message && <p>{message}</p>}
    </div>
  );
}

export default AdminDashboard;