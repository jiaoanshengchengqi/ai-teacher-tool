
# 部署到云平台

## 推荐平台

### 1. Vercel（前端）
1. 访问 https://vercel.com
2. 导入GitHub仓库
3. 配置构建设置：
   - Build Command: `npm install && npm run build`
   - Output Directory: `dist`
   - Install Command: `npm install`
4. 部署

### 2. Railway（全栈）
1. 访问 https://railway.app
2. 连接GitHub仓库
3. 配置环境变量
4. 部署

### 3. Render（全栈）
1. 访问 https://render.com
2. 创建新Web服务
3. 连接GitHub仓库
4. 配置环境变量
5. 部署

## 数据库配置

### Supabase（推荐）
1. 访问 https://supabase.com
2. 创建新项目
3. 获取数据库连接URL
4. 更新环境变量

### PostgreSQL
1. 使用云数据库服务（AWS RDS、Google Cloud SQL等）
2. 获取连接URL
3. 更新环境变量

## 支付配置

### Stripe
1. 访问 https://stripe.com
2. 获取API密钥
3. 更新环境变量

### 微信支付
1. 访问 https://pay.weixin.qq.com
2. 申请商户号
3. 获取API密钥
4. 更新环境变量

### 支付宝
1. 访问 https://open.alipay.com
2. 申请开发者账号
3. 获取应用ID和密钥
4. 更新环境变量

## 测试账号

### 普通用户
- 邮箱: test@example.com
- 密码: password123

### 管理员
- 邮箱: admin@example.com
- 密码: admin123

## 功能测试清单

- [ ] 用户注册/登录
- [ ] 教案生成
- [ ] 模板市场
- [ ] 支付功能
- [ ] 会员系统
- [ ] 数据分析

## 监控和日志

### 推荐工具
- Sentry（错误监控）
- LogRocket（用户行为分析）
- Google Analytics（流量分析）

### 性能优化
- 使用CDN
- 图片压缩
- 代码分割
- 缓存策略

