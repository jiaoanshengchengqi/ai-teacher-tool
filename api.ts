import api from './auth';

export const lessonAPI = {
  // 获取教案列表
  getLessonPlans: async (params: { limit?: number; offset?: number } = {}) => {
    const response = await api.get('/lessons', { params });
    return response.data;
  },

  // 获取教案详情
  getLessonPlan: async (id: number) => {
    const response = await api.get(`/lessons/${id}`);
    return response.data;
  },

  // 创建教案
  createLessonPlan: async (data: any) => {
    const response = await api.post('/lessons', data);
    return response.data;
  },

  // 更新教案
  updateLessonPlan: async (id: number, data: any) => {
    const response = await api.put(`/lessons/${id}`, data);
    return response.data;
  },

  // 删除教案
  deleteLessonPlan: async (id: number) => {
    const response = await api.delete(`/lessons/${id}`);
    return response.data;
  },

  // 生成教案
  generateLesson: async (data: any) => {
    const response = await api.post('/lessons/generate', data);
    return response.data;
  }
};

export const templateAPI = {
  // 获取模板列表
  getTemplates: async (params: { limit?: number; offset?: number } = {}) => {
    const response = await api.get('/templates', { params });
    return response.data;
  },

  // 获取模板详情
  getTemplate: async (id: number) => {
    const response = await api.get(`/templates/${id}`);
    return response.data;
  },

  // 创建模板
  createTemplate: async (data: any) => {
    const response = await api.post('/templates', data);
    return response.data;
  },

  // 更新模板
  updateTemplate: async (id: number, data: any) => {
    const response = await api.put(`/templates/${id}`, data);
    return response.data;
  },

  // 删除模板
  deleteTemplate: async (id: number) => {
    const response = await api.delete(`/templates/${id}`);
    return response.data;
  },

  // 使用模板
  useTemplate: async (id: number, data: any) => {
    const response = await api.post(`/templates/${id}/use`, data);
    return response.data;
  }
};

export default { lessonAPI, templateAPI };