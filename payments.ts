import api from './auth';

export const paymentsAPI = {
  // 获取用户余额
  getBalance: async () => {
    const response = await api.get('/payments/balance');
    return response.data;
  },

  // 创建微信支付订单
  createWechatOrder: async (data: any) => {
    const response = await api.post('/payments/wechat', data);
    return response.data;
  },

  // 创建支付宝订单
  createAlipayOrder: async (data: any) => {
    const response = await api.post('/payments/alipay', data);
    return response.data;
  },

  // 创建包月订阅订单
  createSubscription: async (paymentType: string = 'wechat') => {
    const response = await api.post('/payments/subscribe', { payment_type: paymentType });
    return response.data;
  },

  // 激活包月会员
  activateMonthly: async (paymentId: string) => {
    const response = await api.post('/payments/activate-monthly', { payment_id: paymentId });
    return response.data;
  }
};

export default paymentsAPI;