import React, { useState, useEffect } from 'react';
import { Card, Row, Col, Button, Tag, Space, Modal, Input, Select, message, Rate } from 'antd';
import { 
  PlusOutlined, 
  EyeOutlined, 
  EditOutlined, 
  DeleteOutlined, 
  StarOutlined,
  FileOutlined,
  FileTextOutlined
} from '@ant-design/icons';
import type { ColumnsType } from 'antd/es/table';

const { Search } = Input;
const { Option } = Select;

interface Template {
  id: number;
  title: string;
  subject: string;
  grade: string;
  description: string;
  difficulty: string;
  rating: number;
  usageCount: number;
  isFavorite: boolean;
  createdAt: string;
  tags: string[];
}

const TemplateList: React.FC = () => {
  const [templates, setTemplates] = useState<Template[]>([]);
  const [loading, setLoading] = useState(false);
  const [searchText, setSearchText] = useState('');
  const [subjectFilter, setSubjectFilter] = useState<string>('');
  const [difficultyFilter, setDifficultyFilter] = useState<string>('');
  const [modalVisible, setModalVisible] = useState(false);
  const [selectedTemplate, setSelectedTemplate] = useState<Template | null>(null);

  // 模拟数据
  useEffect(() => {
    const mockData: Template[] = [
      {
        id: 1,
        title: '数学教案模板',
        subject: 'math',
        grade: '10',
        description: '适用于高中数学的标准化教案模板，包含教学目标、教学重点、教学难点等完整结构',
        difficulty: 'medium',
        rating: 4.5,
        usageCount: 234,
        isFavorite: false,
        createdAt: '2024-01-15',
        tags: ['数学', '高中', '标准模板']
      },
      {
        id: 2,
        title: '语文古诗鉴赏模板',
        subject: 'chinese',
        grade: '11',
        description: '专门用于古诗词鉴赏的教案模板，包含背景介绍、诗句解析、意境分析等模块',
        difficulty: 'hard',
        rating: 4.8,
        usageCount: 156,
        isFavorite: true,
        createdAt: '2024-01-14',
        tags: ['语文', '古诗', '鉴赏']
      },
      {
        id: 3,
        title: '英语对话教学模板',
        subject: 'english',
        grade: '7',
        description: '适用于初中英语对话教学的互动式教案模板，强调口语练习和情景模拟',
        difficulty: 'easy',
        rating: 4.2,
        usageCount: 189,
        isFavorite: false,
        createdAt: '2024-01-13',
        tags: ['英语', '对话', '口语']
      },
      {
        id: 4,
        title: '物理实验课模板',
        subject: 'physics',
        grade: '9',
        description: '专门用于物理实验课的教案模板，包含实验目标、实验步骤、安全注意事项等',
        difficulty: 'medium',
        rating: 4.6,
        usageCount: 98,
        isFavorite: false,
        createdAt: '2024-01-12',
        tags: ['物理', '实验', '高中']
      }
    ];
    setTemplates(mockData);
  }, []);

  const filteredTemplates = templates.filter(template => {
    const matchesSearch = template.title.toLowerCase().includes(searchText.toLowerCase()) ||
                         template.description.toLowerCase().includes(searchText.toLowerCase());
    const matchesSubject = !subjectFilter || template.subject === subjectFilter;
    const matchesDifficulty = !difficultyFilter || template.difficulty === difficultyFilter;
    
    return matchesSearch && matchesSubject && matchesDifficulty;
  });

  const subjectMap: { [key: string]: string } = {
    chinese: '语文',
    math: '数学',
    english: '英语',
    physics: '物理',
    chemistry: '化学',
    biology: '生物',
    history: '历史',
    geography: '地理'
  };

  const difficultyMap: { [key: string]: { text: string; color: string } } = {
    easy: { text: '简单', color: 'green' },
    medium: { text: '中等', color: 'orange' },
    hard: { text: '困难', color: 'red' }
  };

  return (
    <div style={{ padding: '24px' }}>
      <Card>
        <div style={{ marginBottom: '16px', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
          <div style={{ display: 'flex', gap: '16px', alignItems: 'center' }}>
            <Search
              placeholder="搜索模板"
              allowClear
              style={{ width: 200 }}
              onSearch={setSearchText}
            />
            <Select
              placeholder="学科筛选"
              style={{ width: 120 }}
              allowClear
              onChange={setSubjectFilter}
            >
              <Option value="chinese">语文</Option>
              <Option value="math">数学</Option>
              <Option value="english">英语</Option>
              <Option value="physics">物理</Option>
              <Option value="chemistry">化学</Option>
              <Option value="biology">生物</Option>
              <Option value="history">历史</Option>
              <Option value="geography">地理</Option>
            </Select>
            <Select
              placeholder="难度筛选"
              style={{ width: 120 }}
              allowClear
              onChange={setDifficultyFilter}
            >
              <Option value="easy">简单</Option>
              <Option value="medium">中等</Option>
              <Option value="hard">困难</Option>
            </Select>
          </div>
          <Button
            type="primary"
            icon={<PlusOutlined />}
            onClick={() => message.info('创建模板功能开发中')}
          >
            创建模板
          </Button>
        </div>

        <Row gutter={[16, 16]}>
          {filteredTemplates.map(template => (
            <Col xs={24} sm={12} md={8} lg={6} key={template.id}>
              <Card
                hoverable
                actions={[
                  <Button
                    key="view"
                    type="text"
                    icon={<EyeOutlined />}
                    onClick={() => {
                      setSelectedTemplate(template);
                      setModalVisible(true);
                    }}
                  >
                    查看
                  </Button>,
                  <Button
                    key="edit"
                    type="text"
                    icon={<EditOutlined />}
                    onClick={() => message.info('编辑模板功能开发中')}
                  >
                    编辑
                  </Button>,
                  <Button
                    key="delete"
                    type="text"
                    danger
                    icon={<DeleteOutlined />}
                    onClick={() => {
                      Modal.confirm({
                        title: '确认删除',
                        content: `确定要删除模板"${template.title}"吗？`,
                        onOk: () => {
                          setTemplates(templates.filter(t => t.id !== template.id));
                          message.success('删除成功');
                        }
                      });
                    }}
                  >
                    删除
                  </Button>,
                  <Button
                    key="favorite"
                    type="text"
                    icon={template.isFavorite ? <StarOutlined style={{ color: '#faad14' }} /> : <StarOutlined />}
                    onClick={() => {
                      setTemplates(templates.map(t => 
                        t.id === template.id ? { ...t, isFavorite: !t.isFavorite } : t
                      ));
                      message.success(template.isFavorite ? '已取消收藏' : '已收藏');
                    }}
                  >
                    {template.isFavorite ? '已收藏' : '收藏'}
                  </Button>
                ]}
              >
                <div style={{ marginBottom: '12px' }}>
                  <Space>
                    <Tag color="blue">{subjectMap[template.subject]}</Tag>
                    <Tag color={difficultyMap[template.difficulty].color}>
                      {difficultyMap[template.difficulty].text}
                    </Tag>
                  </Space>
                </div>
                
                <h3 style={{ marginBottom: '8px', fontSize: '16px' }}>{template.title}</h3>
                <p style={{ color: '#666', fontSize: '14px', marginBottom: '12px', lineHeight: '1.4' }}>
                  {template.description}
                </p>
                
                <div style={{ marginBottom: '12px' }}>
                  <Rate disabled defaultValue={template.rating} style={{ fontSize: '12px' }} />
                  <span style={{ fontSize: '12px', color: '#666', marginLeft: '8px' }}>
                    {template.rating} ({template.usageCount}次使用)
                  </span>
                </div>
                
                <div style={{ marginBottom: '8px' }}>
                  {template.tags.map(tag => (
                    <Tag key={tag} style={{ marginBottom: '4px', fontSize: '12px' }}>
                      {tag}
                    </Tag>
                  ))}
                </div>
              </Card>
            </Col>
          ))}
        </Row>
      </Card>

      <Modal
        title={selectedTemplate?.title}
        visible={modalVisible}
        onCancel={() => setModalVisible(false)}
        footer={[
          <Button key="use" type="primary" icon={<FileOutlined />}>
            使用模板
          </Button>,
          <Button key="favorite">
            {selectedTemplate?.isFavorite ? '取消收藏' : '收藏'}
          </Button>,
          <Button key="close" onClick={() => setModalVisible(false)}>
            关闭
          </Button>
        ]}
        width={800}
      >
        {selectedTemplate && (
          <div>
            <div style={{ marginBottom: '16px' }}>
              <Space>
                <Tag color="blue">{subjectMap[selectedTemplate.subject]}</Tag>
                <Tag color={difficultyMap[selectedTemplate.difficulty].color}>
                  {difficultyMap[selectedTemplate.difficulty].text}
                </Tag>
              </Space>
            </div>
            
            <p><strong>描述：</strong></p>
            <p style={{ marginBottom: '16px', lineHeight: '1.6' }}>
              {selectedTemplate.description}
            </p>
            
            <p><strong>评分：</strong></p>
            <Rate disabled defaultValue={selectedTemplate.rating} style={{ marginBottom: '8px' }} />
            <p style={{ marginBottom: '16px' }}>
              {selectedTemplate.rating} 分 ({selectedTemplate.usageCount} 次使用)
            </p>
            
            <p><strong>标签：</strong></p>
            <div style={{ marginBottom: '16px' }}>
              {selectedTemplate.tags.map(tag => (
                <Tag key={tag} style={{ marginBottom: '4px' }}>
                  {tag}
                </Tag>
              ))}
            </div>
            
            <p><strong>模板内容：</strong></p>
            <div style={{ 
              padding: '16px', 
              backgroundColor: '#f5f5f5', 
              borderRadius: '4px',
              borderLeft: '4px solid #1890ff'
            }}>
              <h4>模板结构：</h4>
              <ul style={{ lineHeight: '1.8' }}>
                <li>教学目标</li>
                <li>教学重点</li>
                <li>教学难点</li>
                <li>教学准备</li>
                <li>教学过程</li>
                <li>板书设计</li>
                <li>作业布置</li>
              </ul>
            </div>
          </div>
        )}
      </Modal>
    </div>
  );
};

export default TemplateList;