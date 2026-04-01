#!/usr/bin/env python3
"""
智能备课助手SaaS平台完整部署脚本
由于环境限制，此脚本提供半自动化部署方案
"""

import os
import sys
import json
import shutil
from pathlib import Path

def create_project_archive():
    """创建项目压缩包"""
    project_path = Path(r"C:\Users\l\.openclaw\workspace\ai-teacher-tool")
    archive_path = Path(r"C:\Users\l\.openclaw\workspace\ai-teacher-tool-complete.zip")
    
    if archive_path.exists():
        archive_path.unlink()
    
    # 创建压缩包
    shutil.make_archive(str(archive_path.with_suffix('')), 'zip', str(project_path))
    
    print(f"项目压缩包已创建: {archive_path}")
    return str(archive_path)

def create_github_instructions():
    """创建GitHub操作说明"""
    instructions = """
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

"""
    
    return instructions

def create_deployment_instructions():
    """创建部署说明"""
    instructions = """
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

"""
    
    return instructions

def create_readme_update():
    """更新README文件"""
    readme_content = """# 智能备课助手SaaS平台 🎓

## 项目简介
基于AI技术的智能备课助手SaaS平台，支持多学科教案生成、模板市场、用户管理、支付等功能。

## 功能特性
- ✅ 教案智能生成
- ✅ 多学科支持（语文、数学、英语等）
- ✅ 模板市场
- ✅ 用户管理
- ✅ 积分系统
- ✅ 订阅服务
- ✅ 支付集成（微信支付、支付宝、Stripe）
- ✅ 数据分析

## 技术栈
- **后端**: FastAPI + PostgreSQL + Redis
- **前端**: React + TypeScript + Ant Design
- **部署**: Docker + 云平台
- **支付**: 微信支付 + 支付宝 + Stripe
- **监控**: Prometheus + Grafana

## 快速开始

### 环境要求
- Python 3.9+
- Node.js 16+
- PostgreSQL 13+
- Redis 6+

### 安装步骤

1. 克隆项目
```bash
git clone https://github.com/YOUR_USERNAME/ai-teacher-tool.git
cd ai-teacher-tool
```

2. 安装依赖
```bash
# 后端
cd backend
pip install -r requirements.txt

# 前端
cd ../frontend
npm install
```

3. 配置环境变量
```bash
cp .env.example .env
# 编辑.env文件，填入相应的配置
```

4. 启动服务
```bash
# 后端
cd backend
python start_server.py

# 前端
cd frontend
npm start
```

5. 访问应用
- 前端: http://localhost:3000
- 后端API: http://localhost:8000

## 收费规则
- 新用户: 5次免费
- 单次使用: 2元
- 包月会员: 19.9元

## 部署说明

详细部署说明请参考 [DEPLOYMENT.md](DEPLOYMENT.md)

## 测试账号
- 普通用户: test@example.com / password123
- 管理员: admin@example.com / admin123

## 贡献指南

1. Fork 项目
2. 创建功能分支
3. 提交更改
4. 推送到分支
5. 创建 Pull Request

## 许可证

MIT License

## 联系方式

- 项目地址: https://github.com/YOUR_USERNAME/ai-teacher-tool
- 问题反馈: Issues
- 邮箱: admin@example.com

---

*最后更新: 2026-03-31*
"""
    
    return readme_content

def main():
    """主函数"""
    print("开始智能备课助手SaaS平台完整部署...")
    
    project_path = Path(r"C:\Users\l\.openclaw\workspace\ai-teacher-tool")
    
    # 1. 创建项目压缩包
    print("步骤1: 创建项目压缩包...")
    archive_path = create_project_archive()
    
    # 2. 创建GitHub操作说明
    print("步骤2: 创建GitHub操作说明...")
    github_instructions = create_github_instructions()
    github_file = project_path / "GITHUB_SETUP.md"
    with open(github_file, 'w', encoding='utf-8') as f:
        f.write(github_instructions)
    
    # 3. 创建部署说明
    print("步骤3: 创建部署说明...")
    deployment_instructions = create_deployment_instructions()
    deployment_file = project_path / "DEPLOYMENT.md"
    with open(deployment_file, 'w', encoding='utf-8') as f:
        f.write(deployment_instructions)
    
    # 4. 更新README
    print("步骤4: 更新README文件...")
    readme_content = create_readme_update()
    readme_file = project_path / "README.md"
    with open(readme_file, 'w', encoding='utf-8') as f:
        f.write(readme_content)
    
    # 5. 创建部署信息文件
    print("步骤5: 创建部署信息...")
    deployment_info = {
        "github_repository": "https://github.com/YOUR_USERNAME/ai-teacher-tool",
        "project_path": str(project_path),
        "archive_path": archive_path,
        "test_accounts": [
            {
                "email": "test@example.com",
                "password": "password123",
                "type": "user"
            },
            {
                "email": "admin@example.com",
                "password": "admin123", 
                "type": "admin"
            }
        ],
        "features": {
            "free_trials": 5,
            "price_per_use": 2,
            "monthly_price": 19.9
        },
        "next_steps": [
            "1. 创建GitHub仓库（见 GITHUB_SETUP.md）",
            "2. 上传项目文件到GitHub",
            "3. 选择云平台部署（见 DEPLOYMENT.md）",
            "4. 配置数据库",
            "5. 配置支付服务",
            "6. 测试功能"
        ]
    }
    
    info_file = project_path / "DEPLOYMENT_INFO.json"
    with open(info_file, 'w', encoding='utf-8') as f:
        json.dump(deployment_info, f, indent=2, ensure_ascii=False)
    
    print("=== 部署准备完成 ===")
    print(f"项目压缩包: {archive_path}")
    print(f"GitHub说明: {github_file}")
    print(f"部署说明: {deployment_file}")
    print(f"更新README: {readme_file}")
    print(f"部署信息: {info_file}")
    
    print("\n=== 部署信息 ===")
    print("GitHub仓库地址: https://github.com/YOUR_USERNAME/ai-teacher-tool")
    print("项目路径: " + str(project_path))
    print("测试账号:")
    for account in deployment_info["test_accounts"]:
        print(f"  {account['type']}: {account['email']} / {account['password']}")
    
    print("\n收费规则:")
    print(f"  新用户免费次数: {deployment_info['features']['free_trials']}")
    print(f"  单次使用价格: {deployment_info['features']['price_per_use']}元")
    print(f"  包月会员价格: {deployment_info['features']['monthly_price']}元")
    
    print("\n下一步操作:")
    for step in deployment_info["next_steps"]:
        print(f"  {step}")
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)