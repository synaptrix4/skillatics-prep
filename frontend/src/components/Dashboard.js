import React, { useState, useEffect } from 'react';
import authAxios from '../api/authAxios';

function Dashboard() {
  const [results, setResults] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    fetchResults();
  }, []);

  const fetchResults = async () => {
    try {
      setLoading(true);
      const response = await authAxios.get('/api/dashboard/my-results');
      setResults(response.data);
      setLoading(false);
    } catch (error) {
      setError(error.response?.data?.error || 'Failed to fetch results');
      setLoading(false);
    }
  };

  const formatDate = (dateString) => {
    const date = new Date(dateString);
    return date.toLocaleDateString() + ' ' + date.toLocaleTimeString();
  };

  if (loading) {
    return <div>Loading your results...</div>;
  }

  if (error) {
    return (
      <div>
        <h2>Error</h2>
        <p>{error}</p>
        <button onClick={fetchResults}>Try Again</button>
      </div>
    );
  }

  return (
    <div>
      <h2>My Quiz Results</h2>
      
      {results.length === 0 ? (
        <p>You haven't taken any quizzes yet. <a href="/quiz">Take your first quiz!</a></p>
      ) : (
        <div>
          <p>Total quizzes taken: {results.length}</p>
          <div>
            {results.map((result, index) => (
              <div key={result._id} style={{ 
                border: '1px solid #ccc', 
                padding: '10px', 
                margin: '10px 0',
                borderRadius: '5px'
              }}>
                <h4>Quiz #{results.length - index}</h4>
                <p><strong>Score:</strong> {result.score} out of {result.total}</p>
                <p><strong>Percentage:</strong> {Math.round((result.score / result.total) * 100)}%</p>
                <p><strong>Date:</strong> {formatDate(result.date_taken)}</p>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}

export default Dashboard;


