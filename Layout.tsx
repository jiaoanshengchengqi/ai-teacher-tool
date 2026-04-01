import React, { useState, useEffect } from 'react';
import { Layout, Menu, Avatar, Dropdown, Badge, Button, Typography, Spin } from 'antd';
import { 
  HomeOutlined, 
  BookOutlined, 
  FileTextOutlined, 
  UserOutlined, 
  SettingOutlined,
  BellOutlined,
  LogoutOutlined,
  MenuFoldOutlined,
  MenuUnfoldOutlined
} from '@ant-design/icons';
import { useNavigate, useLocation } from 'react-router-dom';
import { authAPI } from '../services/auth';

const { Header, Sider, Content } = Layout;
const { Text } = Typography;

interface User {
  id: number;
  username: string;
  email: string;
  avatar_url?: string;
}

const LayoutComponent: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [collapsed, setCollapsed] = useState(false);
  const [user, setUser] = useState<User | null>(null);
  const [loading, setLoading] = useState(true);
  const navigate = useNavigate();
  const location = useLocation();

  useEffect(() => {
    // 模拟用户数据
    const mockUser: User = {
      id: 1,
      username: '张老师',
      email: 'zhang.teacher@example.com',
      avatar_url: ''
    };
    setUser(mockUser);
    setLoading(false);
  }, []);

  const userMenu: any = [
    {
      key: 'profile',
      label: '个人资料',
      icon: <UserOutlined />,
      onClick: () => navigate('/profile')
    },
    {
      key: 'subscription',
      label: '订阅管理',
      icon: <SettingOutlined />,
      onClick: () => navigate('/subscription')
    },
    {
      type: 'divider',
      key: 'divider'
    },
    {
      key: 'logout',
      label: '退出登录',
      icon: <LogoutOutlined />,
      onClick: () => {
        localStorage.removeItem('access_token');
        localStorage.removeItem('user');
        navigate('/login');
      }
    }
  ];

  const menuItems = [
    {
      key: '/',
      icon: <HomeOutlined />,
      label: '首页'
    },
    {
      key: '/lessons',
      icon: <BookOutlined />,
      label: '备课管理'
    },
    {
      key: '/lessons/generate',
      icon: <FileTextOutlined />,
      label: '备课生成'
    },
    {
      key: '/templates',
      icon: <FileTextOutlined />,
      label: '模板库'
    }
  ];

  const handleMenuClick = (key: string) => {
    navigate(key);
  };

  if (loading) {
    return (
      <Layout style={{ minHeight: '100vh' }}>
        <Content style={{ display: 'flex', justifyContent: 'center', alignItems: 'center' }}>
          <Spin size="large" />
        </Content>
      </Layout>
    );
  }

  return (
    <Layout style={{ minHeight: '100vh' }}>
      <Sider 
        trigger={null} 
        collapsible 
        collapsed={collapsed}
        style={{
          overflow: 'auto',
          height: '100vh',
          position: 'fixed',
          left: 0,
          top: 0,
          bottom: 0,
        }}
      >
        <div style={{ 
          height: 64, 
          display: 'flex', 
          alignItems: 'center', 
          justifyContent: collapsed ? 'center' : 'flex-start',
          padding: '0 16px',
          borderBottom: '1px solid #f0f0f0'
        }}>
          {collapsed ? (
            <BookOutlined style={{ fontSize: '24px', color: '#1890ff' }} />
          ) : (
            <div style={{ display: 'flex', alignItems: 'center' }}>
              <BookOutlined style={{ fontSize: '24px', color: '#1890ff', marginRight: '8px' }} />
              <Text strong style={{ fontSize: '16px' }}>备课助手</Text>
            </div>
          )}
        </div>
        
        <Menu
          theme="light"
          mode="inline"
          selectedKeys={[location.pathname]}
          items={menuItems}
          onClick={({ key }) => handleMenuClick(key)}
          style={{ borderRight: 0 }}
        />
      </Sider>
      
      <Layout style={{ marginLeft: collapsed ? 80 : 200, transition: 'margin-left 0.2s' }}>
        <Header style={{ 
          padding: '0 16px', 
          background: '#fff', 
          display: 'flex', 
          alignItems: 'center',
          justifyContent: 'space-between',
          borderBottom: '1px solid #f0f0f0'
        }}>
          <Button
            type="text"
            icon={collapsed ? <MenuUnfoldOutlined /> : <MenuFoldOutlined />}
            onClick={() => setCollapsed(!collapsed)}
            style={{ fontSize: '16px' }}
          />
          
          <div style={{ display: 'flex', alignItems: 'center', gap: '16px' }}>
            <Badge count={3} size="small">
              <Button
                type="text"
                icon={<BellOutlined style={{ fontSize: '18px' }} />}
                style={{ fontSize: '16px' }}
              />
            </Badge>
            
            <Dropdown menu={userMenu} placement="bottomRight">
              <div style={{ 
                display: 'flex', 
                alignItems: 'center', 
                cursor: 'pointer',
                padding: '4px 8px',
                borderRadius: '4px',
                transition: 'background-color 0.2s'
              }}
              onMouseEnter={(e) => e.currentTarget.style.backgroundColor = '#f5f5f5'}
              onMouseLeave={(e) => e.currentTarget.style.backgroundColor = 'transparent'}
              >
                <Avatar 
                  size="small" 
                  src={user?.avatar_url} 
                  icon={<UserOutlined />}
                  style={{ marginRight: '8px' }}
                />
                <Text>{user?.username}</Text>
              </div>
            </Dropdown>
          </div>
        </Header>
        
        <Content style={{ 
          margin: '16px', 
          padding: '24px', 
          background: '#fff', 
          borderRadius: '4px',
          minHeight: 280 
        }}>
          {children}
        </Content>
      </Layout>
    </Layout>
  );
};

export default LayoutComponent;