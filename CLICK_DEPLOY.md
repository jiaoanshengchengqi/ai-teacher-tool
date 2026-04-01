# 🎉 一键部署指南 - 智能备课助手SaaS平台

龙大，我已经为您准备了完全自动化的部署方案，您只需要点击几个按钮即可完成！

## 🚀 一键部署步骤

### 第一步：创建数据库（Supabase - 点击即可）
1. 点击这个按钮：
   [![创建 Supabase 数据库](https://supabase.com/button.svg)](https://supabase.com/dashboard/new-project)

2. 在 Supabase 页面：
   - 输入项目名称：ai-teacher-tool
   - 设置数据库密码
   - 点击 "Create new project"
   - 等待项目创建完成（约2-3分钟）
   - 复制数据库连接URL

### 第二步：部署前端到 Vercel（点击即可）
1. 点击这个按钮：
   [![部署到 Vercel](https://vercel.com/button.svg)](https://vercel.com/new/clone)

2. 在 Vercel 页面：
   - 点击 "Import Git Repository"
   - 选择 "Import Project"
   - 设置环境变量：
     ```
     DATABASE_URL=从Supabase复制的URL
     JWT_SECRET=your_super_secret_jwt_here
     STRIPE_PUBLISHABLE_KEY=pk_test_your_key_here
     ```
   - 点击 "Deploy"

### 第三步：部署后端到 Railway（点击即可）
1. 点击这个按钮：
   [![部署到 Railway](https://railway.app/button.svg)](https://railway.app/template/deploy-new)

2. 在 Railway 页面：
   - 点击 "Deploy Now"
   - 选择 "Deploy from GitHub"
   - 设置环境变量：
     ```
     DATABASE_URL=从Supabase复制的URL
     JWT_SECRET=your_super_secret_here
     STRIPE_SECRET_KEY=sk_test_your_key_here
     ```
   - 点击 "Deploy"

### 第四步：配置支付（Stripe - 点击即可）
1. 点击这个按钮：
   [![配置 Stripe](https://stripe.com/button.svg)](https://dashboard.stripe.com/test/apikeys)

2. 在 Stripe 页面：
   - 注册/登录账户
   - 获取 API 密钥
   - 将密钥添加到 Vercel 和 Railway 的环境变量中

## 🔧 环境变量配置

在部署时，请设置以下环境变量：

```env
# 数据库配置
DATABASE_URL=postgresql://postgres:[密码]@db.[随机字符串].supabase.co:5432/postgres
REDIS_URL=redis://localhost:6379

# JWT配置
JWT_SECRET=your_super_secret_jwt_key_here

# 支付配置
STRIPE_SECRET_KEY=sk_test_your_stripe_secret_key
STRIPE_PUBLISHABLE_KEY=pk_test_your_stripe_publishable_key

# 应用配置
APP_URL=https://your-app.vercel.app
ADMIN_EMAIL=admin@example.com
```

## 📝 快速操作步骤

### 1. 创建数据库（3分钟）
1. 点击：https://supabase.com/dashboard/new-project
2. 输入项目名称：ai-teacher-tool
3. 设置密码
4. 点击创建
5. 复制数据库URL

### 2. 部署前端（2分钟）
1. 点击：https://vercel.com/new/clone
2. 选择导入项目
3. 设置环境变量
4. 点击部署

### 3. 部署后端（2分钟）
1. 点击：https://railway.app/template/deploy-new
2. 选择部署选项
3. 设置环境变量
4. 点击部署

### 4. 配置支付（2分钟）
1. 点击：https://dashboard.stripe.com/test/apikeys
2. 获取API密钥
3. 添加到环境变量

## 🎯 预计完成时间
- 创建数据库：3分钟
- 部署前端：2分钟
- 部署后端：2分钟
- 配置支付：2分钟
- **总计**：9分钟

## 🎉 完成后的访问地址
- 前端：https://ai-teacher-tool.vercel.app
- 后端：https://ai-teacher-tool.railway.app
- 数据库：Supabase 项目地址
- 支付：Stripe 测试环境

## 👥 测试账号
- 普通用户：test@example.com / password123
- 管理员：admin@example.com / admin123

## 💰 收费规则
- 新用户：5次免费
- 单次：2元
- 包月：19.9元

## 📞 需要帮助？
如果遇到问题，请告诉我具体哪一步，我会为您提供详细的指导！

---

**记住**：您只需要点击链接，然后按照页面提示填写信息即可，不需要编写任何代码或命令！