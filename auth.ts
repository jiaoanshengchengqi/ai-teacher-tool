import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8001/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// 请求拦截器 - 添加token到请求头
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('access_token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// 响应拦截器 - 处理token过期等错误
api.interceptors.response.use(
  (response) => {
    return response;
  },
  (error) => {
    if (error.response?.status === 401) {
      // Token过期或无效，清除本地存储并跳转到登录页
      localStorage.removeItem('access_token');
      localStorage.removeItem('user');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

export const authAPI = {
  // 用户登录
  login: async (username: string, password: string) => {
    const response = await api.post('/auth/login', null, {
      params: {
        username,
        password
      }
    });
    return response.data;
  },

  // 用户注册
  register: async (data: {
    username: string;
    email: string;
    password: string;
    confirmPassword: string;
  }) => {
    const response = await api.post('/auth/register', {
      username: data.username,
      email: data.email,
      password: data.password,
      confirmPassword: data.confirmPassword
    });
    return response.data;
  },

  // 获取当前用户信息
  getCurrentUser: async () => {
    const response = await api.get('/auth/me');
    return response.data;
  },

  // 刷新token
  refreshToken: async () => {
    const response = await api.post('/auth/refresh');
    return response.data;
  },

  // 登出
  logout: async () => {
    const response = await api.post('/auth/logout');
    return response.data;
  }
};

export default api;