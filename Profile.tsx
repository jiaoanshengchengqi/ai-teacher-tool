import React, { useState, useEffect } from 'react';
import { Card, Form, Input, Button, Upload, message, Tabs, Row, Col, Statistic, Avatar, Divider } from 'antd';
import { 
  UserOutlined, 
  MailOutlined, 
  PhoneOutlined, 
  UploadOutlined,
  EditOutlined,
  SaveOutlined,
  ExclamationCircleOutlined
} from '@ant-design/icons';
import type { UploadProps } from 'antd/es/upload';

const { TabPane } = Tabs;
const { TextArea } = Input;

interface UserProfile {
  id: number;
  username: string;
  email: string;
  phone: string;
  avatar: string;
  bio: string;
  school: string;
  department: string;
  subject: string;
  experience: string;
  joinDate: string;
  lessonCount: number;
  templateCount: number;
  lastLogin: string;
}

const Profile: React.FC = () => {
  const [form] = Form.useForm();
  const [loading, setLoading] = useState(false);
  const [activeTab, setActiveTab] = useState('basic');
  const [profile, setProfile] = useState<UserProfile | null>(null);
  const [editMode, setEditMode] = useState(false);

  // 模拟用户数据
  useEffect(() => {
    const mockProfile: UserProfile = {
      id: 1,
      username: '张老师',
      email: 'zhang.teacher@example.com',
      phone: '13800138000',
      avatar: '',
      bio: '热爱教育事业，专注于创新教学方法，致力于为学生提供优质的教学体验。',
      school: '北京市第一中学',
      department: '数学教研室',
      subject: '数学',
      experience: '10年',
      joinDate: '2023-01-15',
      lessonCount: 45,
      templateCount: 12,
      lastLogin: '2024-01-15 14:30:00'
    };
    setProfile(mockProfile);
    form.setFieldsValue(mockProfile);
  }, [form]);

  const handleSave = async (values: any) => {
    setLoading(true);
    try {
      // 模拟保存操作
      await new Promise(resolve => setTimeout(resolve, 1000));
      message.success('个人信息更新成功！');
      setEditMode(false);
    } catch (error) {
      message.error('保存失败，请重试');
    } finally {
      setLoading(false);
    }
  };

  const uploadProps: UploadProps = {
    name: 'avatar',
    listType: 'picture-circle',
    maxCount: 1,
    beforeUpload: (file) => {
      const isJpgOrPng = file.type === 'image/jpeg' || file.type === 'image/png';
      if (!isJpgOrPng) {
        message.error('只能上传 JPG/PNG 格式的图片！');
      }
      const isLt2M = file.size / 1024 / 1024 < 2;
      if (!isLt2M) {
        message.error('图片大小不能超过 2MB！');
      }
      return isJpgOrPng && isLt2M;
    },
    onChange: (info) => {
      if (info.file.status === 'done') {
        message.success('头像上传成功！');
        setEditMode(false);
      }
    },
  };

  const tabItems = [
    {
      key: 'basic',
      tab: '基本信息',
      content: (
        <Card title="基本信息">
          <Form
            form={form}
            layout="vertical"
            onFinish={handleSave}
          >
            <Row gutter={16}>
              <Col span={12}>
                <Form.Item
                  name="username"
                  label="用户名"
                  rules={[{ required: true, message: '请输入用户名' }]}
                >
                  <Input prefix={<UserOutlined />} placeholder="请输入用户名" />
                </Form.Item>
              </Col>
              <Col span={12}>
                <Form.Item
                  name="email"
                  label="邮箱"
                  rules={[
                    { required: true, message: '请输入邮箱' },
                    { type: 'email', message: '请输入有效的邮箱地址' }
                  ]}
                >
                  <Input prefix={<MailOutlined />} placeholder="请输入邮箱" />
                </Form.Item>
              </Col>
            </Row>
            
            <Row gutter={16}>
              <Col span={12}>
                <Form.Item
                  name="phone"
                  label="手机号"
                  rules={[
                    { required: true, message: '请输入手机号' },
                    { pattern: /^1[3-9]\d{9}$/, message: '请输入有效的手机号' }
                  ]}
                >
                  <Input prefix={<PhoneOutlined />} placeholder="请输入手机号" />
                </Form.Item>
              </Col>
              <Col span={12}>
                <Form.Item
                  name="subject"
                  label="教学科目"
                >
                  <Input placeholder="请输入教学科目" />
                </Form.Item>
              </Col>
            </Row>
            
            <Form.Item
              name="school"
              label="所属学校"
            >
              <Input placeholder="请输入所属学校" />
            </Form.Item>
            
            <Form.Item
              name="department"
              label="所属部门"
            >
              <Input placeholder="请输入所属部门" />
            </Form.Item>
            
            <Form.Item
              name="bio"
              label="个人简介"
            >
              <TextArea
                rows={4}
                placeholder="请输入个人简介"
                maxLength={200}
                showCount
              />
            </Form.Item>
            
            <Form.Item>
              <Button
                type="primary"
                htmlType="submit"
                loading={loading}
                icon={<SaveOutlined />}
              >
                {editMode ? '保存修改' : '编辑信息'}
              </Button>
              {editMode && (
                <Button
                  style={{ marginLeft: '8px' }}
                  onClick={() => setEditMode(false)}
                >
                  取消
                </Button>
              )}
            </Form.Item>
          </Form>
        </Card>
      )
    },
    {
      key: 'avatar',
      tab: '头像设置',
      content: (
        <Card title="头像设置">
          <Upload {...uploadProps}>
            <Button icon={<UploadOutlined />}>上传头像</Button>
          </Upload>
          <div style={{ marginTop: '16px', color: '#666' }}>
            <p>支持 JPG、PNG 格式</p>
            <p>图片大小不超过 2MB</p>
            <p>建议尺寸：200x200 像素</p>
          </div>
        </Card>
      )
    },
    {
      key: 'stats',
      tab: '使用统计',
      content: (
        <Card title="使用统计">
          <Row gutter={16}>
            <Col span={8}>
              <Statistic
                title="备课数量"
                value={profile?.lessonCount || 0}
                prefix={<EditOutlined />}
                valueStyle={{ color: '#1890ff' }}
              />
            </Col>
            <Col span={8}>
              <Statistic
                title="模板数量"
                value={profile?.templateCount || 0}
                prefix={<UserOutlined />}
                valueStyle={{ color: '#52c41a' }}
              />
            </Col>
            <Col span={8}>
              <Statistic
                title="使用时长"
                value="10个月"
                valueStyle={{ color: '#fa8c16' }}
              />
            </Col>
          </Row>
          
          <Divider />
          
          <Row gutter={16}>
            <Col span={12}>
              <div style={{ padding: '16px', backgroundColor: '#f5f5f5', borderRadius: '4px' }}>
                <p><strong>注册时间：</strong> {profile?.joinDate}</p>
                <p><strong>最后登录：</strong> {profile?.lastLogin}</p>
                <p><strong>教学经验：</strong> {profile?.experience}</p>
              </div>
            </Col>
            <Col span={12}>
              <div style={{ padding: '16px', backgroundColor: '#f5f5f5', borderRadius: '4px' }}>
                <p><strong>活跃度：</strong> 高</p>
                <p><strong>贡献值：</strong> 850</p>
                <p><strong>等级：</strong> 高级教师</p>
              </div>
            </Col>
          </Row>
        </Card>
      )
    },
    {
      key: 'security',
      tab: '安全设置',
      content: (
        <Card title="安全设置">
          <Form layout="vertical">
            <Form.Item label="当前密码">
              <Input.Password placeholder="请输入当前密码" />
            </Form.Item>
            
            <Form.Item label="新密码">
              <Input.Password placeholder="请输入新密码" />
            </Form.Item>
            
            <Form.Item label="确认新密码">
              <Input.Password placeholder="请再次输入新密码" />
            </Form.Item>
            
            <Form.Item>
              <Button type="primary" icon={<SaveOutlined />}>
                修改密码
              </Button>
            </Form.Item>
          </Form>
        </Card>
      )
    }
  ];

  return (
    <div style={{ padding: '24px' }}>
      <Card>
        <div style={{ marginBottom: '24px', textAlign: 'center' }}>
          <Avatar
            size={80}
            src={profile?.avatar}
            icon={<UserOutlined />}
            style={{ marginBottom: '16px' }}
          />
          <h2 style={{ marginBottom: '8px' }}>{profile?.username}</h2>
          <p style={{ color: '#666', marginBottom: '16px' }}>
            {profile?.school} · {profile?.department}
          </p>
          <Button
            type="primary"
            icon={editMode ? <SaveOutlined /> : <EditOutlined />}
            onClick={() => setEditMode(!editMode)}
          >
            {editMode ? '保存修改' : '编辑资料'}
          </Button>
        </div>
        
        <Tabs
          activeKey={activeTab}
          onChange={setActiveTab}
          type="card"
        >
          {tabItems.map(item => (
            <TabPane tab={item.tab} key={item.key}>
              {item.content}
            </TabPane>
          ))}
        </Tabs>
      </Card>
    </div>
  );
};

export default Profile;