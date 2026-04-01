# 智能备课助手 SaaS 平台

这是一个基于 FastAPI + React 的智能备课助手 SaaS 平台，支持一键生成符合义务教育课程标准的详细教案。

## 项目结构

```
ai-teacher-tool-deploy/
├── backend/                 # FastAPI 后端
│   ├── app/
│   │   ├── api/            # API 路由
│   │   ├── config/         # 配置文件
│   │   ├── database/       # 数据库相关
│   │   ├── models/         # 数据模型
│   │   ├── schemas/        # Pydantic 模式
│   │   └── services/       # 业务逻辑
│   ├── main.py            # 应用入口
│   └── requirements.txt    # Python 依赖
├── frontend/               # React 前端
│   ├── public/            # 静态资源
│   ├── src/
│   │   ├── components/    # React 组件
│   │   ├── contexts/      # React Context
│   │   ├── pages/         # 页面组件
│   │   ├── services/      # API 服务
│   │   └── utils/         # 工具函数
│   ├── package.json       # Node.js 依赖
│   └── index.tsx         # 应用入口
├── vercel.json           # Vercel 配置
└── README.md            # 项目说明
```

## 部署到 Vercel

### 前置条件

1. 安装 [Vercel CLI](https://vercel.com/docs/cli)
2. 注册 [Vercel 账户](https://vercel.com/signup)

### 部署步骤

1. **克隆或上传项目**
   ```bash
   # 如果使用 Git
   git clone <your-repo-url>
   cd ai-teacher-tool-deploy
   
   # 或者直接上传项目到 Vercel
   ```

2. **安装依赖**
   ```bash
   # 前端依赖
   cd frontend
   npm install
   cd ..
   
   # 后端依赖
   cd backend
   pip install -r requirements.txt
   cd ..
   ```

3. **配置环境变量**
   在 Vercel 项目设置中添加以下环境变量：
   ```
   DATABASE_URL=your_database_url
   REDIS_URL=your_redis_url
   OPENAI_API_KEY=your_openai_api_key
   ANTHROPIC_API_KEY=your_anthropic_api_key
   STRIPE_SECRET_KEY=your_stripe_secret_key
   WECHAT_APP_ID=your_wechat_app_id
   WECHAT_SECRET=your_wechat_secret
   ALIPAY_APP_ID=your_alipay_app_id
   ALIPAY_PRIVATE_KEY=your_alipay_private_key
   ALIPAY_PUBLIC_KEY=your_alipay_public_key
   ```

4. **部署到 Vercel**
   ```bash
   # 使用 Vercel CLI
   vercel
   ```
   
   或者：
   - 将项目推送到 GitHub
   - 在 Vercel Dashboard 中导入项目
   - Vercel 会自动检测项目类型并部署

### Vercel 配置说明

项目包含 `vercel.json` 配置文件，配置了：

1. **多构架构建**：
   - 前端使用 `@vercel/static-build`（React 静态构建）
   - 后端使用 `@vercel/python`（Python 函数）

2. **路由规则**：
   - `/(.*)` → 前端静态文件
   - `/api/(.*)` → 后端 API 路由

3. **环境变量**：
   - 数据库连接
   - 第三方 API 密钥
   - 支付配置

### 开发环境

#### 启动后端
```bash
cd backend
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

#### 启动前端
```bash
cd frontend
npm start
```

### 功能特性

- 🎯 智能教案生成
- 📚 课程标准适配
- 💳 多种支付方式（微信、支付宝、Stripe）
- 👥 用户认证系统
- 📊 数据可视化
- 🎨 现代化 UI 设计

### 技术栈

**后端**：
- FastAPI
- SQLAlchemy
- PostgreSQL
- Redis
- OpenAI API
- Anthropic Claude
- 微信支付
- 支付宝
- Stripe

**前端**：
- React 18
- TypeScript
- Ant Design
- React Router
- Monaco Editor
- ECharts

### 注意事项

1. **数据库**：生产环境需要配置 PostgreSQL 数据库
2. **缓存**：建议配置 Redis 用于缓存和会话管理
3. **API 密钥**：确保所有 API 密钥都在生产环境中正确配置
4. **域名**：在生产环境中配置自定义域名

### 支持

如有问题，请查看项目文档或提交 Issue。