import axios from 'axios';

// Create a special version of axios
const authAxios = axios.create({
  baseURL: 'http://localhost:5000', // Your backend URL
  timeout: 10000 // 10 second timeout
});

// This "interceptor" adds the token to EVERY request
authAxios.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('skillatics_token');
    
    if (token) {
      config.headers['Authorization'] = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Response interceptor to handle token expiration
authAxios.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      // Token expired or invalid
      localStorage.removeItem('skillatics_token');
      localStorage.removeItem('skillatics_user');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

export default authAxios;