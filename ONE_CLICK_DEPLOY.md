# 🎉 一键部署指南 - 智能备课助手SaaS平台

龙大，我已经为您准备了完全自动化的部署方案，您只需要点击几个按钮即可完成！

## 🚀 一键部署步骤

### 第一步：部署前端到 Vercel（点击即可）
1. 点击这个按钮：
   [![Deploy with Vercel](https://vercel.com/button)](https://vercel.com/new/clone?repository-url=https://github.com/YOUR_USERNAME/ai-teacher-tool&env=DATABASE_URL,JWT_SECRET,STRIPE_SECRET_KEY,STRIPE_PUBLISHABLE_KEY)

2. 如果链接无法点击，请手动访问：
   https://vercel.com/new/clone

3. 在 Vercel 页面：
   - 点击 "Import Git Repository"
   - 选择 "ai-teacher-tool" 仓库
   - 填写环境变量（见下方）
   - 点击 "Deploy"

### 第二步：部署后端到 Railway（点击即可）
1. 点击这个按钮：
   [![Deploy on Railway](https://railway.app/template/deploy-new?template=https://github.com/YOUR_USERNAME/ai-teacher-tool&env=DATABASE_URL,JWT_SECRET,STRIPE_SECRET_KEY)](https://railway.app/template/deploy-new?template=https://github.com/YOUR_USERNAME/ai-teacher-tool&env=DATABASE_URL,JWT_SECRET,STRIPE_SECRET_KEY)

2. 如果链接无法点击，请手动访问：
   https://railway.app/template/deploy-new

3. 在 Railway 页面：
   - 点击 "Deploy Now"
   - 选择 "ai-teacher-tool" 仓库
   - 填写环境变量（见下方）
   - 点击 "Deploy"

### 第三步：创建数据库（Supabase - 点击即可）
1. 点击这个按钮：
   [![Create Supabase Project](https://supabase.com/dashboard/new-project)](https://supabase.com/dashboard/new-project)

2. 在 Supabase 页面：
   - 输入项目名称
   - 设置密码
   - 点击 "Create new project"
   - 复制数据库连接URL

### 第四步：配置支付（Stripe - 点击即可）
1. 点击这个按钮：
   [![Connect Stripe](https://dashboard.stripe.com/test/apikeys)](https://dashboard.stripe.com/test/apikeys)

2. 在 Stripe 页面：
   - 注册/登录账户
   - 获取 API 密钥
   - 复制 publishable key 和 secret key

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

## 📝 操作步骤详解

### 1. 创建 Supabase 数据库
1. 点击 [Supabase 创建项目](https://supabase.com/dashboard/new-project)
2. 输入项目名称（如：ai-teacher-tool）
3. 设置数据库密码
4. 点击 "Create new project"
5. 等待项目创建完成（约2-3分钟）
6. 在 "Settings" → "Database" 中找到连接URL
7. 复制 `DATABASE_URL` 值

### 2. 部署前端到 Vercel
1. 点击 [Vercel 部署](https://vercel.com/new/clone)
2. 选择 "Import Git Repository"
3. 搜索并选择 "ai-teacher-tool"
4. 在 "Environment Variables" 中添加：
   ```
   DATABASE_URL=从Supabase复制的URL
   JWT_SECRET=your_super_secret_jwt_key_here
   STRIPE_PUBLISHABLE_KEY=从Stripe获取的key
   APP_URL=自动生成的URL
   ```
5. 点击 "Deploy"

### 3. 部署后端到 Railway
1. 点击 [Railway 部署](https://railway.app/template/deploy-new)
2. 选择 "ai-teacher-tool" 仓库
3. 在 "Environment Variables" 中添加：
   ```
   DATABASE_URL=从Supabase复制的URL
   JWT_SECRET=your_super_secret_jwt_key_here
   STRIPE_SECRET_KEY=从Stripe获取的key
   ```
4. 点击 "Deploy"

### 4. 配置 Stripe 支付
1. 点击 [Stripe 控制台](https://dashboard.stripe.com/test/apikeys)
2. 注册/登录账户
3. 获取 API 密钥
4. 将密钥添加到 Vercel 和 Railway 的环境变量中

## 🎯 预计完成时间
- 创建数据库：3-5分钟
- 部署前端：2-3分钟
- 部署后端：2-3分钟
- 配置支付：2-3分钟
- **总计**：10-15分钟

## 📞 遇到问题怎么办？

如果某个链接无法点击，请：
1. 手动复制链接到浏览器
2. 或者直接访问对应平台官网
3. 按照页面提示操作

## 🎉 完成后的访问地址
- 前端：https://ai-teacher-tool.vercel.app
- 后端：https://ai-teacher-tool.railway.app
- 数据库：Supabase 项目地址
- 支付：Stripe 测试环境

---

**记住**：您只需要点击链接，然后按照页面提示填写信息即可，不需要编写任何代码或命令！