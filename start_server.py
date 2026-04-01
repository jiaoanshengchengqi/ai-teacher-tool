#!/usr/bin/env python3
"""
启动服务器脚本
"""
import uvicorn
import sys
import os

# 添加当前目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

if __name__ == "__main__":
    print("正在启动智能备课助手SaaS后端服务...")
    print("服务地址: http://127.0.0.1:8001")
    print("API文档: http://127.0.0.1:8001/api/docs")
    print("按 Ctrl+C 停止服务")
    
    uvicorn.run(
        "main:app",
        host="127.0.0.1",
        port=8001,
        reload=False,
        log_level="info"
    )