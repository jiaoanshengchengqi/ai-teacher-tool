# 智能备课助手 SaaS 平台 - 简单部署指南

## 第一步：安装软件（一次性）

### 1. 安装 Git
- 下载：https://git-scm.com/download/win
- 安装：双击安装文件，一路点击 "Next"
- 重启电脑

### 2. 安装 Node.js
- 下载：https://nodejs.org/
- 选择 LTS 版本
- 安装：双击安装文件，一路点击 "Next"
- 重启电脑

### 3. 安装 Vercel CLI
```bash
npm install -g vercel
```

## 第二步：上传到 GitHub

### 1. 打开 PowerShell
- 按 Win + X
- 选择 "Windows PowerShell" 或 "Terminal"

### 2. 配置 Git
```bash
git config --global user.name "你的名字"
git config --global user.email "你的邮箱"
```

### 3. 进入项目目录
```bash
cd "C:\Users\l\.openclaw\workspace\ai-teacher-tool-deploy"
```

### 4. 初始化 Git
```bash
git init
```

### 5. 添加文件
```bash
git add .
```

### 6. 提交代码
```bash
git commit -m "Initial commit: 智能备课助手 SaaS 平台"
```

### 7. 创建 GitHub 仓库
1. 访问 https://github.com/new
2. 仓库名称：`ai-teacher-tool-deploy`
3. 选择 Public/Private
4. 点击 "Create repository"

### 8. 推送到 GitHub
```bash
git remote add origin https://github.com/你的用户名/ai-teacher-tool-deploy.git
git branch -M main
git push -u origin main
```

## 第三步：部署到 Vercel

### 1. 登录 Vercel
```bash
vercel login
```

### 2. 部署项目
```bash
vercel --prod
```

### 3. 配置环境变量
在 Vercel Dashboard 中添加：
- DATABASE_URL
- REDIS_URL
- OPENAI_API_KEY
- ANTHROPIC_API_KEY
- STRIPE_SECRET_KEY
- WECHAT_APP_ID
- WECHAT_SECRET
- ALIPAY_APP_ID
- ALIPAY_PRIVATE_KEY
- ALIPAY_PUBLIC_KEY

## 第四步：完成部署

1. 访问 Vercel 分配的域名
2. 测试功能是否正常
3. 绑定自定义域名（可选）

## 常见问题

### Git 提示 "fatal: remote origin already exists"
```bash
git remote rm origin
git remote add origin https://github.com/你的用户名/ai-teacher-tool-deploy.git
```

### Vercel 部署失败
检查环境变量是否正确配置

### 数据库连接失败
使用 Supabase 创建免费数据库：
- 访问 https://supabase.com
- 创建新项目
- 获取数据库连接字符串

## 需要帮助？

查看完整文档：DEPLOYMENT_GUIDE.md