import React, { useState, useEffect } from 'react';
import { Row, Col, Card, Statistic, Typography, Space, Alert, Button } from 'antd';
import { 
  FileTextOutlined, 
  TeamOutlined, 
  TrophyOutlined, 
  ClockCircleOutlined,
  UserOutlined,
  CreditCardOutlined,
  DownloadOutlined,
  EyeOutlined
} from '@ant-design/icons';
import { useAuth } from '../contexts/AuthContext';
import { lessonAPI, templateAPI } from '../services/api';
import { paymentsAPI } from '../services/payments';

const { Title, Text } = Typography;

const Dashboard: React.FC = () => {
  const { user } = useAuth();
  const [stats, setStats] = useState({
    totalLessons: 0,
    totalTemplates: 0,
    totalViews: 0,
    totalLikes: 0,
    recentLessons: [] as Array<{ view_count: number; like_count: number }>,
    popularTemplates: [] as Array<{ id: number; name: string }>
  });
  const [userBalance, setUserBalance] = useState({
    balance: 0,
    free_uses: 5,
    is_monthly_member: false
  });
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchDashboardData();
    fetchUserBalance();
  }, []);

  const fetchUserBalance = async () => {
    try {
      const response = await paymentsAPI.getBalance();
      setUserBalance(response);
    } catch (error) {
      console.error('Failed to fetch user balance:', error);
    }
  };

  const fetchDashboardData = async () => {
    try {
      // 模拟教案统计
      const mockLessons = [
        { view_count: 156, like_count: 23 },
        { view_count: 89, like_count: 12 },
        { view_count: 234, like_count: 45 },
        { view_count: 67, like_count: 8 },
        { view_count: 198, like_count: 34 }
      ];
      
      // 模拟模板统计
      const mockTemplates = [
        { id: 1, name: '数学教案模板' },
        { id: 2, name: '语文古诗鉴赏模板' },
        { id: 3, name: '英语对话教学模板' }
      ];
      
      // 计算统计数据
      const totalViews = mockLessons.reduce((sum: number, lesson: any) => sum + lesson.view_count, 0);
      const totalLikes = mockLessons.reduce((sum: number, lesson: any) => sum + lesson.like_count, 0);
      
      setStats({
        totalLessons: mockLessons.length,
        totalTemplates: mockTemplates.length,
        totalViews,
        totalLikes,
        recentLessons: mockLessons.slice(0, 3),
        popularTemplates: mockTemplates.slice(0, 3)
      });
    } catch (error) {
      console.error('Failed to fetch dashboard data:', error);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div style={{ textAlign: 'center', padding: '50px' }}>
        <Text>加载中...</Text>
      </div>
    );
  }

  return (
    <div>
      <div style={{ marginBottom: 24 }}>
        <Title level={2}>欢迎回来，{user?.username || '用户'}！</Title>
        <Text type="secondary">
          这是您的智能备课助手工作台
        </Text>
      </div>

      {/* 统计卡片 */}
      <Row gutter={[16, 16]} style={{ marginBottom: 24 }}>
        <Col xs={24} sm={12} lg={6}>
          <Card>
            <Statistic
              title="总教案数"
              value={stats.totalLessons}
              prefix={<FileTextOutlined />}
              valueStyle={{ color: '#1890ff' }}
            />
          </Card>
        </Col>
        <Col xs={24} sm={12} lg={6}>
          <Card>
            <Statistic
              title="模板数量"
              value={stats.totalTemplates}
              prefix={<TeamOutlined />}
              valueStyle={{ color: '#52c41a' }}
            />
          </Card>
        </Col>
        <Col xs={24} sm={12} lg={6}>
          <Card>
            <Statistic
              title="总浏览量"
              value={stats.totalViews}
              prefix={<EyeOutlined />}
              valueStyle={{ color: '#fa8c16' }}
            />
          </Card>
        </Col>
        <Col xs={24} sm={12} lg={6}>
          <Card>
            <Statistic
              title="总点赞数"
              value={stats.totalLikes}
              prefix={<DownloadOutlined />}
              valueStyle={{ color: '#722ed1' }}
            />
          </Card>
        </Col>
      </Row>

      {/* 收费信息卡片 */}
      <Row gutter={[16, 16]} style={{ marginBottom: 24 }}>
        <Col xs={24} sm={12} lg={8}>
          <Card>
            <Space direction="vertical" size="middle" style={{ width: '100%' }}>
              <div style={{ display: 'flex', alignItems: 'center', gap: 8 }}>
                <TrophyOutlined style={{ color: '#faad14', fontSize: 24 }} />
                <div>
                  <div style={{ fontSize: 14, color: '#666' }}>剩余免费次数</div>
                  <div style={{ fontSize: 24, fontWeight: 'bold', color: '#1890ff' }}>
                    {userBalance.free_uses}
                  </div>
                </div>
              </div>
              <Text type="secondary">免费次数用完后开始计费</Text>
            </Space>
          </Card>
        </Col>
        <Col xs={24} sm={12} lg={8}>
          <Card>
            <Space direction="vertical" size="middle" style={{ width: '100%' }}>
              <div style={{ display: 'flex', alignItems: 'center', gap: 8 }}>
                <CreditCardOutlined style={{ color: '#52c41a', fontSize: 24 }} />
                <div>
                  <div style={{ fontSize: 14, color: '#666' }}>账户余额</div>
                  <div style={{ fontSize: 24, fontWeight: 'bold', color: '#52c41a' }}>
                    ¥{userBalance.balance.toFixed(2)}
                  </div>
                </div>
              </div>
              <Text type="secondary">单次生成：¥2.0</Text>
            </Space>
          </Card>
        </Col>
        <Col xs={24} sm={12} lg={8}>
          <Card>
            <Space direction="vertical" size="middle" style={{ width: '100%' }}>
              <div style={{ display: 'flex', alignItems: 'center', gap: 8 }}>
                <UserOutlined style={{ color: '#1890ff', fontSize: 24 }} />
                <div>
                  <div style={{ fontSize: 14, color: '#666' }}>会员状态</div>
                  <div style={{ fontSize: 16, fontWeight: 'bold', color: userBalance.is_monthly_member ? '#52c41a' : '#ff4d4f' }}>
                    {userBalance.is_monthly_member ? '月度会员' : '普通用户'}
                  </div>
                </div>
              </div>
              {userBalance.is_monthly_member ? (
                <Text type="success">无限次生成教案</Text>
              ) : (
                <Button type="primary" block onClick={() => window.location.href = '/subscription'}>
                  开通月度会员 ¥19.9/月
                </Button>
              )}
            </Space>
          </Card>
        </Col>
      </Row>

      {/* 积分和订阅状态 */}
      <Row gutter={[16, 16]} style={{ marginBottom: 24 }}>
        <Col xs={24} sm={12} lg={8}>
          <Card>
            <Space direction="vertical" size="middle" style={{ width: '100%' }}>
              <div style={{ display: 'flex', alignItems: 'center', gap: 8 }}>
                <TrophyOutlined style={{ color: '#faad14', fontSize: 24 }} />
                <div>
                  <div style={{ fontSize: 14, color: '#666' }}>当前积分</div>
                  <div style={{ fontSize: 24, fontWeight: 'bold', color: '#1890ff' }}>
                    850
                  </div>
                </div>
              </div>
              <Button type="primary" block>
                获取更多积分
              </Button>
            </Space>
          </Card>
        </Col>
        <Col xs={24} sm={12} lg={8}>
          <Card>
            <Space direction="vertical" size="middle" style={{ width: '100%' }}>
              <div style={{ display: 'flex', alignItems: 'center', gap: 8 }}>
                <CreditCardOutlined style={{ color: '#52c41a', fontSize: 24 }} />
                <div>
                  <div style={{ fontSize: 14, color: '#666' }}>订阅状态</div>
                  <div style={{ fontSize: 16, fontWeight: 'bold', color: '#52c41a' }}>
                    专业版
                  </div>
                </div>
              </div>
              <Button type="primary" block>
                升级订阅
              </Button>
            </Space>
          </Card>
        </Col>
        <Col xs={24} sm={12} lg={8}>
          <Card>
            <Space direction="vertical" size="middle" style={{ width: '100%' }}>
              <div style={{ display: 'flex', alignItems: 'center', gap: 8 }}>
                <ClockCircleOutlined style={{ color: '#1890ff', fontSize: 24 }} />
                <div>
                  <div style={{ fontSize: 14, color: '#666' }}>最近活动</div>
                  <div style={{ fontSize: 14, color: '#333' }}>
                    {stats.recentLessons.length > 0 ? '最近有教案生成' : '暂无活动记录'}
                  </div>
                </div>
              </div>
              <Button type="default" block>
                查看历史
              </Button>
            </Space>
          </Card>
        </Col>
      </Row>

      {/* 快速操作 */}
      <Row gutter={[16, 16]} style={{ marginBottom: 24 }}>
        <Col xs={24} lg={12}>
          <Card title="快速操作" extra={<Button type="link">查看全部</Button>}>
            <Space direction="vertical" size="middle" style={{ width: '100%' }}>
              <Button 
                type="primary" 
                icon={<FileTextOutlined />}
                style={{ width: '100%' }}
                onClick={() => window.location.href = '/lessons/generate'}
              >
                生成新教案
              </Button>
              <Button 
                icon={<TeamOutlined />}
                style={{ width: '100%' }}
                onClick={() => window.location.href = '/templates'}
              >
                浏览模板市场
              </Button>
              <Button 
                icon={<UserOutlined />}
                style={{ width: '100%' }}
                onClick={() => window.location.href = '/profile'}
              >
                个人中心
              </Button>
            </Space>
          </Card>
        </Col>
        <Col xs={24} lg={12}>
          <Card title="最近教案">
            <Space direction="vertical" size="middle" style={{ width: '100%' }}>
              {stats.recentLessons.map((lesson: any, index: number) => (
                <div key={index} style={{ 
                  padding: '12px', 
                  background: '#f5f5f5', 
                  borderRadius: '6px',
                  cursor: 'pointer'
                }} onClick={() => window.location.href = `/lessons/${lesson.id}`}>
                  <div style={{ fontWeight: 'bold' }}>{lesson.title}</div>
                  <div style={{ fontSize: 12, color: '#666' }}>
                    {lesson.grade} {lesson.subject} · {lesson.created_at}
                  </div>
                </div>
              ))}
              {stats.recentLessons.length === 0 && (
                <Text type="secondary">暂无教案记录</Text>
              )}
            </Space>
          </Card>
        </Col>
      </Row>

      {/* 使用提示 */}
      <Alert
        message="使用提示"
        description="生成教案需要消耗1积分，新用户注册赠送10积分。您可以通过完成每日任务、分享教案或升级订阅来获取更多积分。"
        type="info"
        showIcon
      />
    </div>
  );
};

export default Dashboard;