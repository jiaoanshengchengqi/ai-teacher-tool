#!/usr/bin/env python3
"""
测试前端登录功能
"""
import requests
import json

def test_backend_login():
    """测试后端登录API"""
    print("=== 测试后端登录API ===")
    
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
            print("✅ 后端登录API正常")
            print(f"响应内容: {response.json()}")
            return True
        else:
            print(f"❌ 后端登录API异常: {response.status_code}")
            print(f"响应内容: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ 后端登录API失败: {e}")
        return False

def test_backend_health():
    """测试后端健康检查"""
    print("\n=== 测试后端健康检查 ===")
    
    try:
        response = requests.get("http://127.0.0.1:8001/health", timeout=5)
        
        if response.status_code == 200:
            print("✅ 后端健康检查正常")
            return True
        else:
            print(f"❌ 后端健康检查异常: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ 后端健康检查失败: {e}")
        return False

def test_frontend_access():
    """测试前端应用访问"""
    print("\n=== 测试前端应用访问 ===")
    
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
    print("开始测试智能备课助手SaaS平台登录功能...")
    
    backend_health = test_backend_health()
    backend_login = test_backend_login()
    frontend_access = test_frontend_access()
    
    print(f"\n=== 测试结果 ===")
    print(f"后端健康检查: {'✅ 正常' if backend_health else '❌ 异常'}")
    print(f"后端登录API: {'✅ 正常' if backend_login else '❌ 异常'}")
    print(f"前端应用访问: {'✅ 正常' if frontend_access else '❌ 异常'}")
    
    if backend_health and backend_login and frontend_access:
        print("🎉 所有测试通过！登录功能应该可以正常工作。")
        print("🔑 测试账号: RANJINGFENG / 15185486046AB")
        print("🌐 访问地址: http://localhost:3000")
        print("💡 请在浏览器中访问上述地址进行登录测试")
    else:
        print("⚠️  存在问题，需要进一步检查。")