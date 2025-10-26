import React, { useState } from 'react';
import {
  Box,
  Container,
  Typography,
  Button,
  Card,
  CardContent,
  Alert,
  CircularProgress,
  Paper,
  Grid
} from '@mui/material';
import { PlayArrow as PlayIcon } from '@mui/icons-material';
import Editor from '@monaco-editor/react';
import authAxios from '../api/authAxios';

const CodeEditor = () => {
  const [code, setCode] = useState('// Write your code here\nprint("Hello, World!")');
  const [output, setOutput] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleRunCode = async () => {
    try {
      setLoading(true);
      setError('');
      setOutput('');
      
      const response = await authAxios.post('/api/code/run', {
        code: code
      });
      
      setOutput(JSON.stringify(response.data, null, 2));
    } catch (error) {
      setError(error.response?.data?.error || 'Failed to run code');
    } finally {
      setLoading(false);
    }
  };

  const handleEditorChange = (value) => {
    setCode(value || '');
  };

  return (
    <Container maxWidth="xl">
      <Box display="flex" justifyContent="space-between" alignItems="center" mb={3}>
        <Typography variant="h4">
          Code Editor
        </Typography>
        <Button
          variant="contained"
          startIcon={loading ? <CircularProgress size={20} /> : <PlayIcon />}
          onClick={handleRunCode}
          disabled={loading}
        >
          {loading ? 'Running...' : 'Run Code'}
        </Button>
      </Box>

      {error && (
        <Alert severity="error" sx={{ mb: 2 }}>
          {error}
        </Alert>
      )}

      <Grid container spacing={2}>
        <Grid item xs={12} md={8}>
          <Card>
            <CardContent sx={{ p: 0 }}>
              <Box sx={{ height: '60vh' }}>
                <Editor
                  height="100%"
                  defaultLanguage="python"
                  value={code}
                  onChange={handleEditorChange}
                  theme="vs-dark"
                  options={{
                    minimap: { enabled: false },
                    fontSize: 14,
                    lineNumbers: 'on',
                    roundedSelection: false,
                    scrollBeyondLastLine: false,
                    automaticLayout: true,
                  }}
                />
              </Box>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} md={4}>
          <Card>
            <CardContent>
              <Typography variant="h6" gutterBottom>
                Output
              </Typography>
              <Paper
                sx={{
                  p: 2,
                  height: '60vh',
                  backgroundColor: '#1e1e1e',
                  color: '#ffffff',
                  fontFamily: 'monospace',
                  overflow: 'auto',
                  whiteSpace: 'pre-wrap'
                }}
              >
                {output || 'Output will appear here...'}
              </Paper>
            </CardContent>
          </Card>
        </Grid>
      </Grid>

      <Box mt={2}>
        <Alert severity="info">
          This is a simulated code execution environment. In a production system, 
          this would integrate with a secure code execution service like Judge0 or Docker.
        </Alert>
      </Box>
    </Container>
  );
};

export default CodeEditor;
