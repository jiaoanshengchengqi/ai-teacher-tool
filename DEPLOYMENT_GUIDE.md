# 智能备课助手 SaaS 平台 - 完整部署指南

## 第一步：安装必要软件

### 1. 安装 Git
下载地址：https://git-scm.com/download/win
- 运行安装程序，一路点击 "Next"
- 安装完成后重启终端

### 2. 安装 Node.js
下载地址：https://nodejs.org/
- 选择 LTS 版本
- 运行安装程序，一路点击 "Next"
- 安装完成后重启终端

### 3. 安装 Vercel CLI
```bash
npm i -g vercel
```

## 第二步：GitHub 上传

### 1. 配置 Git
```bash
git config --global user.name "你的名字"
git config --global user.email "你的邮箱"
```

### 2. 初始化 Git 仓库
```bash
cd "C:\Users\l\.openclaw\workspace\ai-teacher-tool-deploy"
git init
```

### 3. 添加文件并提交
```bash
git add .
git commit -m "Initial commit: 智能备课助手 SaaS 平台"
```

### 4. 创建 GitHub 仓库
1. 访问 https://github.com/new
2. 填写仓库名称：`ai-teacher-tool-deploy`
3. 选择 Public/Private
4. 点击 "Create repository"

### 5. 关联并推送到 GitHub
```bash
git remote add origin https://github.com/你的用户名/ai-teacher-tool-deploy.git
git branch -M main
git push -u origin main
```

## 第三步：Vercel 部署

### 1. 登录 Vercel
```bash
vercel login
```

### 2. 导入项目
```bash
vercel --prod
```

### 3. 配置环境变量
在 Vercel Dashboard 中添加以下环境变量：
```
DATABASE_URL=postgresql://user:password@host:port/database
REDIS_URL=redis://host:port
OPENAI_API_KEY=your_openai_api_key
ANTHROPIC_API_KEY=your_anthropic_api_key
STRIPE_SECRET_KEY=your_stripe_secret_key
WECHAT_APP_ID=your_wechat_app_id
WECHAT_SECRET=your_wechat_secret
ALIPAY_APP_ID=your_alipay_app_id
ALIPAY_PRIVATE_KEY=your_alipay_private_key
ALIPAY_PUBLIC_KEY=your_alipay_public_key
```

## 第四步：数据库配置

### 1. 创建数据库
推荐使用 Supabase：
- 访问 https://supabase.com
- 创建新项目
- 获取数据库连接字符串

### 2. 运行数据库迁移
```bash
cd backend
python -c "from app.database import init_db; init_db()"
```

## 第五步：域名配置

### 1. 绑定自定义域名
在 Vercel Dashboard 中添加你的域名

### 2. 配置 DNS
在域名注册商处添加 CNAME 记录指向 Vercel

## 部署检查清单

- [ ] Git 已安装
- [ ] Node.js 已安装
- [ ] Vercel CLI 已安装
- [ ] 项目已上传到 GitHub
- [ ] Vercel 项目已创建
- [ ] 环境变量已配置
- [ ] 数据库已创建并连接
- [ ] 域名已配置（可选）

## 常见问题

### 1. Git 安装失败
尝试手动下载：https://git-scm.com/download/win

### 2. Vercel 部署失败
检查环境变量是否正确配置

### 3. 数据库连接失败
确保数据库服务正在运行，连接字符串正确

### 4. 前端构建失败
```bash
cd frontend
npm install
npm run build
```

## 支持

如有问题，请查看：
- Vercel 文档：https://vercel.com/docs
- GitHub 文档：https://docs.github.com
- 项目文档：README.md