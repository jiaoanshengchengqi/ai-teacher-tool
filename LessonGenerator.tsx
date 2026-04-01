import React, { useState } from 'react';
import { Card, Form, Input, Button, Select, message, Spin, Divider, Modal, Radio, Alert } from 'antd';
import { BookOutlined, FileTextOutlined, RobotOutlined, CrownOutlined } from '@ant-design/icons';
import { useNavigate } from 'react-router-dom';

const { TextArea } = Input;
const { Option } = Select;

const LessonGenerator: React.FC = () => {
  const [form] = Form.useForm();
  const [loading, setLoading] = useState(false);
  const [paymentLoading, setPaymentLoading] = useState(false);
  const [paymentModalVisible, setPaymentModalVisible] = useState(false);
  const [paymentType, setPaymentType] = useState('alipay');
  const navigate = useNavigate();

  const handleGenerate = async (values: any) => {
    setLoading(true);
    try {
      // 模拟生成备课内容
      await new Promise(resolve => setTimeout(resolve, 3000));
      
      message.success('备课内容生成成功！');
      navigate('/lessons');
    } catch (error) {
      message.error('生成失败，请重试');
    } finally {
      setLoading(false);
    }
  };

  const handlePayment = async () => {
    setPaymentLoading(true);
    try {
      // 模拟支付处理
      await new Promise(resolve => setTimeout(resolve, 2000));
      message.success('支付成功！');
      setPaymentModalVisible(false);
      // 重新生成教案
      handleGenerate(form.getFieldsValue());
    } catch (error) {
      message.error('支付失败，请重试');
    } finally {
      setPaymentLoading(false);
    }
  };

  return (
    <div style={{ padding: '24px', maxWidth: '1000px', margin: '0 auto' }}>
      <Card title={<><BookOutlined /> 智能备课生成器</>} style={{ marginBottom: '24px' }}>
        <Form
          form={form}
          layout="vertical"
          onFinish={handleGenerate}
        >
          <Form.Item
            name="subject"
            label="学科"
            rules={[{ required: true, message: '请选择学科' }]}
          >
            <Select placeholder="请选择学科">
              <Option value="chinese">语文</Option>
              <Option value="math">数学</Option>
              <Option value="english">英语</Option>
              <Option value="physics">物理</Option>
              <Option value="chemistry">化学</Option>
              <Option value="biology">生物</Option>
              <Option value="history">历史</Option>
              <Option value="geography">地理</Option>
            </Select>
          </Form.Item>

          <Form.Item
            name="grade"
            label="年级"
            rules={[{ required: true, message: '请选择年级' }]}
          >
            <Select placeholder="请选择年级">
              <Option value="1">一年级</Option>
              <Option value="2">二年级</Option>
              <Option value="3">三年级</Option>
              <Option value="4">四年级</Option>
              <Option value="5">五年级</Option>
              <Option value="6">六年级</Option>
              <Option value="7">初一</Option>
              <Option value="8">初二</Option>
              <Option value="9">初三</Option>
              <Option value="10">高一</Option>
              <Option value="11">高二</Option>
              <Option value="12">高三</Option>
            </Select>
          </Form.Item>

          <Form.Item
            name="topic"
            label="课题/主题"
            rules={[{ required: true, message: '请输入课题' }]}
          >
            <Input placeholder="例如：二次函数的性质" />
          </Form.Item>

          <Form.Item
            name="duration"
            label="课时长度"
            rules={[{ required: true, message: '请选择课时长度' }]}
          >
            <Select placeholder="请选择课时长度">
              <Option value="45">45分钟</Option>
              <Option value="90">90分钟</Option>
              <Option value="180">180分钟</Option>
            </Select>
          </Form.Item>

          <Form.Item
            name="difficulty"
            label="难度等级"
            rules={[{ required: true, message: '请选择难度等级' }]}
          >
            <Select placeholder="请选择难度等级">
              <Option value="easy">简单</Option>
              <Option value="medium">中等</Option>
              <Option value="hard">困难</Option>
            </Select>
          </Form.Item>

          <Form.Item
            name="requirements"
            label="特殊要求"
          >
            <TextArea
              rows={4}
              placeholder="请输入特殊要求，如：需要包含互动环节、需要多媒体素材等"
            />
          </Form.Item>

          <Form.Item>
            <Button
              type="primary"
              htmlType="submit"
              loading={loading}
              icon={<RobotOutlined />}
              size="large"
              style={{ width: '100%' }}
            >
              {loading ? '生成中...' : '开始生成备课内容（3元/次）'}
            </Button>
          </Form.Item>

          <Alert
            message="付费说明"
            description="每次生成教案需要支付3元费用，包月订阅29元可无限次生成教案。"
            type="info"
            showIcon
            style={{ marginTop: '16px' }}
          />
        </Form>
      </Card>

      <Card title={<><FileTextOutlined /> 备课说明</>} style={{ marginTop: '24px' }}>
        <div style={{ lineHeight: '1.8' }}>
          <p><strong>使用说明：</strong></p>
          <ul>
            <li>请填写完整的备课信息，系统将根据您的需求生成个性化的备课内容</li>
            <li>生成的备课内容将包含教学目标、教学重点、教学难点、教学过程等完整内容</li>
            <li>支持语文、数学、英语等主要学科，覆盖小学到高中全年级</li>
            <li>生成的备课内容可以导出为Word文档格式</li>
          </ul>
          <Divider />
          <p><strong>生成流程：</strong></p>
          <ol>
            <li>填写基本信息（学科、年级、课题）</li>
            <li>设置课时长度和难度等级</li>
            <li>如有特殊要求，请在特殊要求中说明</li>
            <li>点击"开始生成备课内容"按钮</li>
            <li>等待AI生成完成（约3-5分钟）</li>
            <li>查看并编辑生成的备课内容</li>
          </ol>
        </div>
      </Card>

      <Modal
        title="确认支付"
        visible={paymentModalVisible}
        onOk={handlePayment}
        onCancel={() => setPaymentModalVisible(false)}
        confirmLoading={paymentLoading}
        okText="确认支付"
        cancelText="取消"
        width={400}
      >
        <div>
          <div style={{ marginBottom: '16px' }}>
            <h4>支付项目</h4>
            <p>智能备课生成 - 单次付费</p>
          </div>
          
          <div style={{ marginBottom: '16px' }}>
            <h4>支付金额</h4>
            <p style={{ fontSize: '24px', color: '#1890ff', fontWeight: 'bold' }}>
              ¥3.0
            </p>
          </div>
          
          <div style={{ marginBottom: '16px' }}>
            <h4>支付方式</h4>
            <Radio.Group value={paymentType} onChange={(e) => setPaymentType(e.target.value)}>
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
          
          <div style={{ marginBottom: '16px' }}>
            <h4>推荐</h4>
            <Button 
              type="link" 
              onClick={() => {
                // 这里可以跳转到订阅页面
                message.info('推荐您购买包月订阅，更划算！');
              }}
            >
              <CrownOutlined /> 包月订阅29元，无限次生成
            </Button>
          </div>
        </div>
      </Modal>
    </div>
  );
};

export default LessonGenerator;