import React, { useState, useEffect } from 'react';
import { Card, Table, Button, Tag, Space, message, Modal, Input, Select, DatePicker } from 'antd';
import { 
  PlusOutlined, 
  EditOutlined, 
  DeleteOutlined, 
  EyeOutlined, 
  SearchOutlined,
  DownloadOutlined,
  FilterOutlined
} from '@ant-design/icons';
import type { ColumnsType } from 'antd/es/table';
import moment from 'moment';

const { Search } = Input;
const { Option } = Select;
const { RangePicker } = DatePicker;

interface Lesson {
  id: number;
  title: string;
  subject: string;
  grade: string;
  duration: string;
  difficulty: string;
  createdAt: string;
  status: string;
  viewCount: number;
  likeCount: number;
}

const LessonList: React.FC = () => {
  const [lessons, setLessons] = useState<Lesson[]>([]);
  const [loading, setLoading] = useState(false);
  const [searchText, setSearchText] = useState('');
  const [subjectFilter, setSubjectFilter] = useState<string>('');
  const [statusFilter, setStatusFilter] = useState<string>('');
  const [dateRange, setDateRange] = useState<any>(null);
  const [modalVisible, setModalVisible] = useState(false);
  const [selectedLesson, setSelectedLesson] = useState<Lesson | null>(null);

  // 模拟数据
  useEffect(() => {
    const mockData: Lesson[] = [
      {
        id: 1,
        title: '二次函数的性质',
        subject: 'math',
        grade: '10',
        duration: '45',
        difficulty: 'medium',
        createdAt: '2024-01-15',
        status: 'published',
        viewCount: 156,
        likeCount: 23
      },
      {
        id: 2,
        title: '古代诗歌鉴赏',
        subject: 'chinese',
        grade: '11',
        duration: '90',
        difficulty: 'hard',
        createdAt: '2024-01-14',
        status: 'draft',
        viewCount: 89,
        likeCount: 12
      },
      {
        id: 3,
        title: '一般过去时',
        subject: 'english',
        grade: '7',
        duration: '45',
        difficulty: 'easy',
        createdAt: '2024-01-13',
        status: 'published',
        viewCount: 234,
        likeCount: 45
      }
    ];
    setLessons(mockData);
  }, []);

  const columns: ColumnsType<Lesson> = [
    {
      title: '课题名称',
      dataIndex: 'title',
      key: 'title',
      render: (text) => <span style={{ fontWeight: 500 }}>{text}</span>
    },
    {
      title: '学科',
      dataIndex: 'subject',
      key: 'subject',
      render: (subject) => {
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
        return <Tag color="blue">{subjectMap[subject] || subject}</Tag>;
      }
    },
    {
      title: '年级',
      dataIndex: 'grade',
      key: 'grade',
      render: (grade) => `${grade}年级`
    },
    {
      title: '时长',
      dataIndex: 'duration',
      key: 'duration',
      render: (duration) => `${duration}分钟`
    },
    {
      title: '难度',
      dataIndex: 'difficulty',
      key: 'difficulty',
      render: (difficulty) => {
        const difficultyMap: { [key: string]: { text: string; color: string } } = {
          easy: { text: '简单', color: 'green' },
          medium: { text: '中等', color: 'orange' },
          hard: { text: '困难', color: 'red' }
        };
        const config = difficultyMap[difficulty];
        return <Tag color={config.color}>{config.text}</Tag>;
      }
    },
    {
      title: '状态',
      dataIndex: 'status',
      key: 'status',
      render: (status) => {
        const statusMap: { [key: string]: { text: string; color: string } } = {
          draft: { text: '草稿', color: 'default' },
          published: { text: '已发布', color: 'success' },
          archived: { text: '已归档', color: 'gray' }
        };
        const config = statusMap[status];
        return <Tag color={config.color}>{config.text}</Tag>;
      }
    },
    {
      title: '浏览/点赞',
      key: 'engagement',
      render: (_, record) => (
        <span>
          {record.viewCount} / {record.likeCount}
        </span>
      )
    },
    {
      title: '创建时间',
      dataIndex: 'createdAt',
      key: 'createdAt',
      render: (date) => moment(date).format('YYYY-MM-DD')
    },
    {
      title: '操作',
      key: 'action',
      render: (_, record) => (
        <Space size="middle">
          <Button
            type="link"
            icon={<EyeOutlined />}
            onClick={() => {
              setSelectedLesson(record);
              setModalVisible(true);
            }}
          >
            查看
          </Button>
          <Button
            type="link"
            icon={<EditOutlined />}
            onClick={() => message.info('编辑功能开发中')}
          >
            编辑
          </Button>
          <Button
            type="link"
            danger
            icon={<DeleteOutlined />}
            onClick={() => {
              Modal.confirm({
                title: '确认删除',
                content: `确定要删除备课"${record.title}"吗？`,
                onOk: () => {
                  setLessons(lessons.filter(l => l.id !== record.id));
                  message.success('删除成功');
                }
              });
            }}
          >
            删除
          </Button>
        </Space>
      )
    }
  ];

  const filteredLessons = lessons.filter(lesson => {
    const matchesSearch = lesson.title.toLowerCase().includes(searchText.toLowerCase());
    const matchesSubject = !subjectFilter || lesson.subject === subjectFilter;
    const matchesStatus = !statusFilter || lesson.status === statusFilter;
    const matchesDate = !dateRange || 
      (moment(lesson.createdAt).isAfter(moment(dateRange[0])) && 
       moment(lesson.createdAt).isBefore(moment(dateRange[1])));
    
    return matchesSearch && matchesSubject && matchesStatus && matchesDate;
  });

  return (
    <div style={{ padding: '24px' }}>
      <Card>
        <div style={{ marginBottom: '16px', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
          <div style={{ display: 'flex', gap: '16px', alignItems: 'center' }}>
            <Search
              placeholder="搜索课题名称"
              allowClear
              style={{ width: 200 }}
              onSearch={setSearchText}
              prefix={<SearchOutlined />}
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
              placeholder="状态筛选"
              style={{ width: 120 }}
              allowClear
              onChange={setStatusFilter}
            >
              <Option value="draft">草稿</Option>
              <Option value="published">已发布</Option>
              <Option value="archived">已归档</Option>
            </Select>
            <RangePicker
              style={{ width: 240 }}
              onChange={setDateRange}
            />
          </div>
          <Button
            type="primary"
            icon={<PlusOutlined />}
            onClick={() => message.info('创建备课功能开发中')}
          >
            新建备课
          </Button>
        </div>

        <Table
          columns={columns}
          dataSource={filteredLessons}
          rowKey="id"
          pagination={{
            total: filteredLessons.length,
            pageSize: 10,
            showSizeChanger: true,
            showQuickJumper: true,
            showTotal: (total, range) => `第 ${range[0]}-${range[1]} 条，共 ${total} 条`
          }}
        />
      </Card>

      <Modal
        title={selectedLesson?.title}
        visible={modalVisible}
        onCancel={() => setModalVisible(false)}
        footer={[
          <Button key="download" icon={<DownloadOutlined />}>
            导出文档
          </Button>,
          <Button key="close" onClick={() => setModalVisible(false)}>
            关闭
          </Button>
        ]}
        width={800}
      >
        {selectedLesson && (
          <div>
            <p><strong>学科：</strong> {selectedLesson.subject}</p>
            <p><strong>年级：</strong> {selectedLesson.grade}年级</p>
            <p><strong>时长：</strong> {selectedLesson.duration}分钟</p>
            <p><strong>难度：</strong> {selectedLesson.difficulty}</p>
            <p><strong>状态：</strong> {selectedLesson.status}</p>
            <p><strong>浏览量：</strong> {selectedLesson.viewCount}</p>
            <p><strong>点赞数：</strong> {selectedLesson.likeCount}</p>
            <p><strong>创建时间：</strong> {moment(selectedLesson.createdAt).format('YYYY-MM-DD HH:mm')}</p>
            <div style={{ marginTop: '16px', padding: '16px', backgroundColor: '#f5f5f5', borderRadius: '4px' }}>
              <p><strong>备课内容预览：</strong></p>
              <p>这里将显示备课内容的具体内容，包括教学目标、教学重点、教学难点、教学过程等...</p>
            </div>
          </div>
        )}
      </Modal>
    </div>
  );
};

export default LessonList;