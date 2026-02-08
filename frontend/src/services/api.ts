import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000/api/v1';

// Create axios instance
const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add request interceptor to attach token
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

// Add response interceptor to handle token refresh
api.interceptors.response.use(
  (response) => response,
  async (error) => {
    const originalRequest = error.config;
    
    if (error.response?.status === 401 && !originalRequest._retry) {
      originalRequest._retry = true;
      
      try {
        const refreshToken = localStorage.getItem('refresh_token');
        const response = await axios.post(`${API_BASE_URL}/auth/refresh/`, {
          refresh: refreshToken,
        });
        
        const { access } = response.data;
        localStorage.setItem('access_token', access);
        
        originalRequest.headers.Authorization = `Bearer ${access}`;
        return api(originalRequest);
      } catch (refreshError) {
        // Refresh failed, logout user
        localStorage.removeItem('access_token');
        localStorage.removeItem('refresh_token');
        window.location.href = '/login';
        return Promise.reject(refreshError);
      }
    }
    
    return Promise.reject(error);
  }
);

// Authentication services
export const authService = {
  login: async (email: string, password: string) => {
    const response = await api.post('/auth/login/', { email, password });
    const { access, refresh, user } = response.data;
    localStorage.setItem('access_token', access);
    localStorage.setItem('refresh_token', refresh);
    return { user };
  },
  
  register: async (userData: any) => {
    const response = await api.post('/auth/register/', userData);
    const { access, refresh, user } = response.data;
    localStorage.setItem('access_token', access);
    localStorage.setItem('refresh_token', refresh);
    return { user };
  },
  
  logout: async () => {
    const refreshToken = localStorage.getItem('refresh_token');
    await api.post('/auth/logout/', { refresh: refreshToken });
    localStorage.removeItem('access_token');
    localStorage.removeItem('refresh_token');
  },
  
  getCurrentUser: async () => {
    const response = await api.get('/auth/me/');
    return response.data;
  },
};

// Case services
export const caseService = {
  getCases: async (params?: any) => {
    const response = await api.get('/cases/', { params });
    return response.data;
  },
  
  getCase: async (id: string) => {
    const response = await api.get(`/cases/${id}/`);
    return response.data;
  },
  
  createCase: async (caseData: any) => {
    const response = await api.post('/cases/', caseData);
    return response.data;
  },
  
  updateCase: async (id: string, caseData: any) => {
    const response = await api.patch(`/cases/${id}/`, caseData);
    return response.data;
  },
  
  updateStatus: async (id: string, status: string, notes?: string) => {
    const response = await api.post(`/cases/${id}/update_status/`, { status, notes });
    return response.data;
  },
  
  getMyCases: async () => {
    const response = await api.get('/cases/my_cases/');
    return response.data;
  },
  
  getCaseNotes: async (id: string) => {
    const response = await api.get(`/cases/${id}/notes/`);
    return response.data;
  },
  
  addCaseNote: async (id: string, content: string, isInternal: boolean = false) => {
    const response = await api.post(`/cases/${id}/notes/`, { content, is_internal: isInternal });
    return response.data;
  },
};

// Document services
export const documentService = {
  uploadDocument: async (caseId: string, file: File, documentType: string, description?: string) => {
    const formData = new FormData();
    formData.append('case', caseId);
    formData.append('file', file);
    formData.append('document_type', documentType);
    if (description) formData.append('description', description);
    
    const response = await api.post('/documents/', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    });
    return response.data;
  },
  
  getDocuments: async (caseId?: string) => {
    const params = caseId ? { case: caseId } : {};
    const response = await api.get('/documents/', { params });
    return response.data;
  },
  
  downloadDocument: async (id: string) => {
    const response = await api.get(`/documents/${id}/download/`);
    return response.data;
  },
};

// User services
export const userService = {
  getUsers: async () => {
    const response = await api.get('/users/');
    return response.data;
  },
  
  getUser: async (id: string) => {
    const response = await api.get(`/users/${id}/`);
    return response.data;
  },
  
  updateUser: async (id: string, userData: any) => {
    const response = await api.patch(`/users/${id}/`, userData);
    return response.data;
  },
};

// Report services
export const reportService = {
  getCasesSummary: async () => {
    const response = await api.get('/reports/cases_summary/');
    return response.data;
  },
  
  getProcessingTimes: async () => {
    const response = await api.get('/reports/processing_times/');
    return response.data;
  },
  
  getSubmissionVolume: async () => {
    const response = await api.get('/reports/submission_volume/');
    return response.data;
  },
  
  getUserActivity: async () => {
    const response = await api.get('/reports/user_activity/');
    return response.data;
  },
};

// Workflow services
export const workflowService = {
  getTriageQueue: async () => {
    const response = await api.get('/workflows/triage_queue/');
    return response.data;
  },
  
  getMyAssignments: async () => {
    const response = await api.get('/workflows/my_assignments/');
    return response.data;
  },
  
  assignCase: async (caseId: string, userId: string) => {
    const response = await api.post('/workflows/assign_case/', { case_id: caseId, user_id: userId });
    return response.data;
  },
  
  getUrgentCases: async () => {
    const response = await api.get('/workflows/urgent_cases/');
    return response.data;
  },
  
  getOverdueCases: async () => {
    const response = await api.get('/workflows/overdue_cases/');
    return response.data;
  },
};

export default api;
