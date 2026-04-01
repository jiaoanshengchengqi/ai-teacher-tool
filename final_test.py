#!/usr/bin/env python3
"""
测试前端应用的登录功能
"""
import requests
import json

def test_backend():
    """测试后端API"""
    print("=== 测试后端API ===")
    
    # 测试健康检查
    try:
        response = requests.get("http://127.0.0.1:8001/health", timeout=5)
        if response.status_code == 200:
            print("✅ 后端健康检查正常")
        else:
            print(f"❌ 后端健康检查异常: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ 后端健康检查失败: {e}")
        return False
    
    # 测试用户登录
    try:
        response = requests.post(
            "http://127.0.0.1:8001/api/auth/login",
            params={
                "username": "RANJINGFENG",
                "password": "15185486046AB"
            },
            timeout=5
        )
        if response.status_code == 200:
            print("✅ 用户登录API正常")
            return True
        else:
            print(f"❌ 用户登录API异常: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ 用户登录API失败: {e}")
        return False

def test_frontend():
    """测试前端应用"""
    print("\n=== 测试前端应用 ===")
    
    # 测试前端应用是否能正常访问
    try:
        response = requests.get("http://localhost:3000", timeout=10)
        if response.status_code == 200:
            print("✅ 前端应用可以正常访问")
            return True
        else:
            print(f"❌ 前端应用访问失败: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ 前端应用访问失败: {e}")
        return False

if __name__ == "__main__":
    print("开始测试智能备课助手SaaS平台...")
    
    backend_ok = test_backend()
    frontend_ok = test_frontend()
    
    print(f"\n=== 测试结果 ===")
    print(f"后端API: {'✅ 正常' if backend_ok else '❌ 异常'}")
    print(f"前端应用: {'✅ 正常' if frontend_ok else '❌ 异常'}")
    
    if backend_ok and frontend_ok:
        print("🎉 前端和后端都正常工作！")
        print("🔑 测试账号: RANJINGFENG / 15185486046AB")
        print("🌐 访问地址: http://localhost:3000")
        print("💡 请在浏览器中访问上述地址进行登录测试")
    else:
        print("⚠️  存在问题，需要进一步检查。")