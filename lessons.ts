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

export default lessonAPI;