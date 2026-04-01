import React, { useState } from 'react';
import { Card, Row, Col, Button, Tag, Divider, Space, Alert, Modal, Radio, message } from 'antd';
import { 
  CrownOutlined, 
  CheckOutlined, 
  ExclamationCircleOutlined,
  RocketOutlined,
  StarOutlined,
  GiftOutlined,
  TeamOutlined,
  ThunderboltOutlined
} from '@ant-design/icons';

const { Meta } = Card;
const { Group } = Radio;

interface Plan {
  id: number;
  name: string;
  price: number;
  period: string;
  features: string[];
  popular: boolean;
  recommended: boolean;
  description: string;
  benefits: string[];
}

interface Subscription {
  currentPlan: string;
  expiresAt: string;
  status: string;
}

const SubscriptionPage: React.FC = () => {
  const [loading, setLoading] = useState(false);
  const [modalVisible, setModalVisible] = useState(false);
  const [selectedPlan, setSelectedPlan] = useState<Plan | null>(null);
  const [paymentMethod, setPaymentMethod] = useState('alipay');

  // 模拟当前订阅信息
  const currentSubscription: Subscription = {
    currentPlan: 'basic',
    expiresAt: '2024-04-15',
    status: 'active'
  };

  const plans: Plan[] = [
    {
      id: 1,
      name: '基础版',
      price: 0,
      period: '永久免费',
      popular: false,
      recommended: false,
      description: '适合个人教师使用，基本功能完全免费',
      features: [
        '每月生成 10 份备课内容',
        '基础模板库访问',
        '标准导出格式',
        '社区支持'
      ],
      benefits: [
        '完全免费使用',
        '无需付费',
        '基础功能齐全'
      ]
    },
    {
      id: 2,
      name: '专业版',
      price: 29,
      period: '月付',
      popular: true,
      recommended: true,
      description: '适合专业教师，功能更强大，性价比更高',
      features: [
        '无限备课内容生成',
        '高级模板库访问',
        '多种导出格式',
        '优先客服支持',
        'AI 优化建议',
        '数据分析报告'
      ],
      benefits: [
        '无限使用',
        'AI 优化功能',
        '数据分析',
        '优先客服'
      ]
    },
    {
      id: 3,
      name: '企业版',
      price: 299,
      period: '年付',
      popular: false,
      recommended: false,
      description: '适合学校和教育机构，团队协作功能',
      features: [
        '无限备课内容生成',
        '完整模板库',
        '所有导出格式',
        '专属客服经理',
        '团队协作功能',
        '定制化需求',
        'API 接口',
        '培训服务'
      ],
      benefits: [
        '团队协作',
        '专属客服',
        '定制开发',
        'API 支持',
        '专业培训'
      ]
    }
  ];

  const handleSubscribe = (plan: Plan) => {
    setSelectedPlan(plan);
    setModalVisible(true);
  };

  const handleConfirmSubscribe = async () => {
    if (!selectedPlan) return;
    
    setLoading(true);
    try {
      // 模拟支付处理
      await new Promise(resolve => setTimeout(resolve, 2000));
      message.success('订阅成功！');
      setModalVisible(false);
    } catch (error) {
      message.error('订阅失败，请重试');
    } finally {
      setLoading(false);
    }
  };

  const getStatusColor = (status: string) => {
    switch (status) {
      case 'active': return 'green';
      case 'expired': return 'red';
      case 'cancelled': return 'orange';
      default: return 'default';
    }
  };

  const getStatusText = (status: string) => {
    switch (status) {
      case 'active': return '有效';
      case 'expired': return '已过期';
      case 'cancelled': return '已取消';
      default: return '未知';
    }
  };

  return (
    <div style={{ padding: '24px' }}>
      <div style={{ marginBottom: '24px' }}>
        <Alert
          message="当前订阅状态"
          description={`当前套餐：${plans.find(p => p.id === 2)?.name} | 到期时间：${currentSubscription.expiresAt} | 状态：${getStatusText(currentSubscription.status)}`}
          type="info"
          showIcon
        />
      </div>

      <Row gutter={[24, 24]}>
        {plans.map(plan => (
          <Col xs={24} sm={12} lg={8} key={plan.id}>
            <Card
              hoverable
              bordered={plan.recommended}
              style={{
                border: plan.recommended ? '2px solid #1890ff' : '1px solid #d9d9d9',
                position: 'relative'
              }}
              actions={[
                <Button
                  type={plan.popular ? 'primary' : 'default'}
                  size="large"
                  block
                  onClick={() => handleSubscribe(plan)}
                  icon={plan.price === 0 ? <GiftOutlined /> : <CrownOutlined />}
                >
                  {plan.price === 0 ? '当前套餐' : '立即订阅'}
                </Button>
              ]}
            >
              {plan.popular && (
                <div style={{
                  position: 'absolute',
                  top: '10px',
                  right: '10px',
                  background: '#ff4d4f',
                  color: 'white',
                  padding: '2px 8px',
                  borderRadius: '12px',
                  fontSize: '12px'
                }}>
                  最受欢迎
                </div>
              )}
              
              {plan.recommended && (
                <div style={{
                  position: 'absolute',
                  top: '10px',
                  right: '10px',
                  background: '#1890ff',
                  color: 'white',
                  padding: '2px 8px',
                  borderRadius: '12px',
                  fontSize: '12px'
                }}>
                  推荐
                </div>
              )}

              <Meta
                title={
                  <div style={{ textAlign: 'center', marginBottom: '16px' }}>
                    <h2 style={{ marginBottom: '8px' }}>
                      {plan.name}
                      {plan.price === 0 && <Tag color="green">免费</Tag>}
                    </h2>
                    <div style={{ fontSize: '24px', fontWeight: 'bold', color: '#1890ff' }}>
                      ¥{plan.price}
                      <span style={{ fontSize: '16px', color: '#666', marginLeft: '4px' }}>
                        /{plan.period}
                      </span>
                    </div>
                  </div>
                }
                description={
                  <div>
                    <p style={{ textAlign: 'center', marginBottom: '16px', color: '#666' }}>
                      {plan.description}
                    </p>
                    
                    <Divider />
                    
                    <div>
                      <h4 style={{ marginBottom: '12px' }}>
                        <ThunderboltOutlined /> 功能特性
                      </h4>
                      <ul style={{ paddingLeft: '20px', marginBottom: '16px' }}>
                        {plan.features.map((feature, index) => (
                          <li key={index} style={{ marginBottom: '8px', color: '#333' }}>
                            <CheckOutlined style={{ color: '#52c41a', marginRight: '8px' }} />
                            {feature}
                          </li>
                        ))}
                      </ul>
                      
                      <h4 style={{ marginBottom: '12px' }}>
                        <StarOutlined /> 独特优势
                      </h4>
                      <ul style={{ paddingLeft: '20px' }}>
                        {plan.benefits.map((benefit, index) => (
                          <li key={index} style={{ marginBottom: '8px', color: '#333' }}>
                            <CheckOutlined style={{ color: '#52c41a', marginRight: '8px' }} />
                            {benefit}
                          </li>
                        ))}
                      </ul>
                    </div>
                  </div>
                }
              />
            </Card>
          </Col>
        ))}
      </Row>

      <div style={{ marginTop: '48px', textAlign: 'center' }}>
        <h2>为什么选择我们？</h2>
        <Row gutter={[24, 24]} style={{ marginTop: '24px' }}>
          <Col xs={24} sm={8}>
            <div style={{ padding: '24px', textAlign: 'center' }}>
              <TeamOutlined style={{ fontSize: '48px', color: '#1890ff', marginBottom: '16px' }} />
              <h3>专业团队</h3>
              <p>由资深教育专家和AI技术专家组成，为您提供最优质的服务</p>
            </div>
          </Col>
          <Col xs={24} sm={8}>
            <div style={{ padding: '24px', textAlign: 'center' }}>
              <RocketOutlined style={{ fontSize: '48px', color: '#52c41a', marginBottom: '16px' }} />
              <h3>快速高效</h3>
              <p>AI技术驱动，快速生成高质量的备课内容，节省您的时间</p>
            </div>
          </Col>
          <Col xs={24} sm={8}>
            <div style={{ padding: '24px', textAlign: 'center' }}>
              <GiftOutlined style={{ fontSize: '48px', color: '#fa8c16', marginBottom: '16px' }} />
              <h3>贴心服务</h3>
              <p>7×24小时客服支持，随时为您解答疑问和处理问题</p>
            </div>
          </Col>
        </Row>
      </div>

      <Modal
        title={`确认订阅 - ${selectedPlan?.name}`}
        visible={modalVisible}
        onOk={handleConfirmSubscribe}
        onCancel={() => setModalVisible(false)}
        confirmLoading={loading}
        okText="确认支付"
        cancelText="取消"
        width={500}
      >
        <div>
          <div style={{ marginBottom: '16px' }}>
            <h4>订阅套餐</h4>
            <p>{selectedPlan?.name} - ¥{selectedPlan?.price}/{selectedPlan?.period}</p>
          </div>
          
          <div style={{ marginBottom: '16px' }}>
            <h4>支付方式</h4>
            <Radio.Group value={paymentMethod} onChange={(e) => setPaymentMethod(e.target.value)}>
              <Radio value="alipay">
                <span>支付宝</span>
              </Radio>
              <Radio value="wechat">
                <span>微信支付</span>
              </Radio>
              <Radio value="card">
                <span>银行卡</span>
              </Radio>
            </Radio.Group>
          </div>
          
          <Alert
            message="支付说明"
            description="订阅成功后，您将立即获得对应套餐的所有功能权限。支持随时取消订阅，已支付费用不退还。"
            type="info"
            showIcon
          />
        </div>
      </Modal>
    </div>
  );
};

export default SubscriptionPage;