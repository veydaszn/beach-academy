import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000/api/v1';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add token to requests
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('access_token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

export const authService = {
  login: (email, password) => api.post('/accounts/auth/login/', { email, password }),
  register: (userData) => api.post('/accounts/auth/register/', userData),
  logout: () => localStorage.removeItem('access_token'),
  getCurrentUser: () => api.get('/accounts/auth/me/'),
};

export const studentService = {
  getAll: (params) => api.get('/students/students/', { params }),
  getById: (id) => api.get(`/students/students/${id}/`),
  create: (data) => api.post('/students/students/', data),
  update: (id, data) => api.put(`/students/students/${id}/`, data),
  delete: (id) => api.delete(`/students/students/${id}/`),
};

export const teacherService = {
  getAll: (params) => api.get('/teachers/teachers/', { params }),
  getById: (id) => api.get(`/teachers/teachers/${id}/`),
  create: (data) => api.post('/teachers/teachers/', data),
  update: (id, data) => api.put(`/teachers/teachers/${id}/`, data),
  delete: (id) => api.delete(`/teachers/teachers/${id}/`),
};

export const attendanceService = {
  getAll: (params) => api.get('/attendance/attendance/', { params }),
  create: (data) => api.post('/attendance/attendance/', data),
  bulkMark: (data) => api.post('/attendance/attendance/bulk_mark/', data),
};

export const gradeService = {
  getAll: (params) => api.get('/grades/grades/', { params }),
  create: (data) => api.post('/grades/grades/', data),
  getStudentGrades: (studentId) => api.get(`/grades/grades/student_grades/?student_id=${studentId}`),
};

export const dashboardService = {
  getAdminDashboard: () => api.get('/dashboard/admin/'),
  getStudentDashboard: () => api.get('/dashboard/student/'),
  getTeacherDashboard: () => api.get('/dashboard/teacher/'),
};

export default api;
