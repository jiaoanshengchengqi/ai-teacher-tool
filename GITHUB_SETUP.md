
# GitHub仓库创建说明

## 自动创建（推荐）

1. 访问 https://github.com
2. 登录你的GitHub账户
3. 点击右上角的 "+" 号，选择 "New repository"
4. 填写以下信息：
   - Repository name: ai-teacher-tool
   - Description: 智能备课助手SaaS平台
   - 设置为 Public
   - 不要勾选 "Add a README file"（我们会自动添加）
5. 点击 "Create repository"

## 手动上传文件

1. 下载项目压缩包：ai-teacher-tool-complete.zip
2. 解压到本地
3. 在项目根目录打开终端
4. 运行以下命令：

```bash
# 初始化git仓库
git init

# 添加远程仓库（替换YOUR_USERNAME为你的GitHub用户名）
git remote add origin https://github.com/YOUR_USERNAME/ai-teacher-tool.git

# 添加所有文件
git add .

# 提交代码
git commit -m "Initial commit: AI Teacher Tool SaaS platform"

# 推送到GitHub
git push -u origin main
```

## 环境变量配置

创建 `.env` 文件（复制自 `.env.example`）：

```env
# 数据库配置
DATABASE_URL=postgresql://username:password@localhost:5432/ai_teacher_tool
REDIS_URL=redis://localhost:6379

# JWT配置
JWT_SECRET=your_super_secret_jwt_key_here

# 支付配置
STRIPE_SECRET_KEY=sk_test_your_stripe_secret_key
STRIPE_PUBLISHABLE_KEY=pk_test_your_stripe_publishable_key

# 应用配置
APP_URL=http://localhost:3000
ADMIN_EMAIL=admin@example.com
```

