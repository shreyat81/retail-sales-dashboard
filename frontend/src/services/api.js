import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:5001/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Health check
export const healthCheck = async () => {
  return api.get('/health');
};

// File upload
export const uploadFile = async (file) => {
  const formData = new FormData();
  formData.append('file', file);
  
  return api.post('/upload', formData, {
    headers: {
      'Content-Type': 'multipart/form-data',
    },
  });
};

// Trigger ETL
export const triggerETL = async (filename) => {
  return api.post('/etl/trigger', { filename });
};

// Dashboard data
export const getSummary = async () => {
  return api.get('/dashboard/summary');
};

export const getDailySales = async (limit = 30) => {
  return api.get('/dashboard/daily-sales', { params: { limit } });
};

export const getTopProducts = async (limit = 10, sortBy = 'revenue') => {
  return api.get('/dashboard/top-products', { params: { limit, sort_by: sortBy } });
};

export const getCategoryBreakdown = async () => {
  return api.get('/dashboard/category-breakdown');
};

// ETL logs
export const getETLLogs = async (limit = 20) => {
  return api.get('/etl/logs', { params: { limit } });
};

// Recent sales
export const getRecentSales = async (limit = 50) => {
  return api.get('/sales/recent', { params: { limit } });
};

export default api;