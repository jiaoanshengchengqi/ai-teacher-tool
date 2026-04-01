# 智能备课助手 SaaS 平台 - 快速部署脚本
# 请在 PowerShell 中运行此脚本

Write-Host "=== 智能备课助手 SaaS 平台部署脚本 ===" -ForegroundColor Green

# 检查必要工具
Write-Host "检查必要工具..." -ForegroundColor Yellow

# 检查 Git
try {
    git --version | Out-Null
    Write-Host "✓ Git 已安装" -ForegroundColor Green
} catch {
    Write-Host "✗ Git 未安装，请手动下载安装: https://git-scm.com/download/win" -ForegroundColor Red
    Read-Host "按 Enter 继续..."
}

# 检查 Node.js
try {
    node --version | Out-Null
    Write-Host "✓ Node.js 已安装" -ForegroundColor Green
} catch {
    Write-Host "✗ Node.js 未安装，请手动下载安装: https://nodejs.org/" -ForegroundColor Red
    Read-Host "按 Enter 继续..."
}

# 检查 npm
try {
    npm --version | Out-Null
    Write-Host "✓ npm 已安装" -ForegroundColor Green
} catch {
    Write-Host "✗ npm 未安装" -ForegroundColor Red
    Read-Host "按 Enter 继续..."
}

# 安装 Vercel CLI
Write-Host "安装 Vercel CLI..." -ForegroundColor Yellow
npm install -g vercel

# 配置 Git
Write-Host "配置 Git..." -ForegroundColor Yellow
$gitName = Read-Host "请输入你的 Git 用户名"
$gitEmail = Read-Host "请输入你的 Git 邮箱"

git config --global user.name "$gitName"
git config --global user.email "$gitEmail"

# 初始化 Git 仓库
Write-Host "初始化 Git 仓库..." -ForegroundColor Yellow
cd "C:\Users\l\.openclaw\workspace\ai-teacher-tool-deploy"
git init

# 添加文件
Write-Host "添加文件到 Git..." -ForegroundColor Yellow
git add .

# 提交代码
Write-Host "提交代码..." -ForegroundColor Yellow
git commit -m "Initial commit: 智能备课助手 SaaS 平台"

Write-Host "=== Git 配置完成 ===" -ForegroundColor Green
Write-Host ""
Write-Host "请按以下步骤继续：" -ForegroundColor Yellow
Write-Host "1. 访问 https://github.com/new 创建新仓库" -ForegroundColor White
Write-Host "2. 仓库名称：ai-teacher-tool-deploy" -ForegroundColor White
Write-Host "3. 选择 Public/Private" -ForegroundColor White
Write-Host "4. 点击 'Create repository'" -ForegroundColor White
Write-Host "5. 运行以下命令关联并推送到 GitHub：" -ForegroundColor White
Write-Host "   git remote add origin https://github.com/你的用户名/ai-teacher-tool-deploy.git" -ForegroundColor White
Write-Host "   git branch -M main" -ForegroundColor White
Write-Host "   git push -u origin main" -ForegroundColor White
Write-Host ""
Write-Host "6. 部署到 Vercel：" -ForegroundColor White
Write-Host "   vercel --prod" -ForegroundColor White
Write-Host ""
Write-Host "7. 在 Vercel Dashboard 中配置环境变量" -ForegroundColor White