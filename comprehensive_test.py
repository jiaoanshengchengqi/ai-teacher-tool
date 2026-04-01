#!/usr/bin/env python3
"""
完整的前端登录注册功能测试
"""
import requests
import json

def test_backend_health():
    """测试后端健康检查"""
    print("=== 测试后端健康检查 ===")
    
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

def test_existing_user_login():
    """测试现有用户登录"""
    print("\n=== 测试现有用户登录 ===")
    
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
            result = response.json()
            print("✅ 现有用户登录成功")
            print(f"用户名: {result['user']['username']}")
            print(f"Token: {result['access_token'][:50]}...")
            print(f"积分: {result['user']['credits']}")
            return True
        else:
            print(f"❌ 现有用户登录失败: {response.status_code}")
            print(f"错误信息: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ 现有用户登录失败: {e}")
        return False

def test_new_user_registration():
    """测试新用户注册"""
    print("\n=== 测试新用户注册 ===")
    
    test_user = {
        "username": "testuser_auto",
        "email": "testuser_auto@example.com",
        "password": "testpass123",
        "confirmPassword": "testpass123"
    }
    
    try:
        response = requests.post(
            "http://127.0.0.1:8001/api/auth/register",
            json=test_user,
            timeout=5
        )
        
        if response.status_code == 200:
            result = response.json()
            print("✅ 新用户注册成功")
            print(f"用户名: {result['user']['username']}")
            print(f"邮箱: {result['user']['email']}")
            print(f"积分: {result['user']['credits']}")
            
            # 测试新用户登录
            login_response = requests.post(
                "http://127.0.0.1:8001/api/auth/login",
                params={
                    "username": test_user["username"],
                    "password": test_user["password"]
                },
                timeout=5
            )
            
            if login_response.status_code == 200:
                print("✅ 新用户登录测试成功")
                return True
            else:
                print(f"❌ 新用户登录测试失败: {login_response.status_code}")
                return False
        else:
            print(f"❌ 新用户注册失败: {response.status_code}")
            print(f"错误信息: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ 新用户注册失败: {e}")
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

def test_api_endpoints():
    """测试API端点"""
    print("\n=== 测试API端点 ===")
    
    endpoints = [
        ("健康检查", "GET", "http://127.0.0.1:8001/health"),
        ("登录API", "POST", "http://127.0.0.1:8001/api/auth/login"),
        ("注册API", "POST", "http://127.0.0.1:8001/api/auth/register"),
    ]
    
    all_passed = True
    
    for name, method, url in endpoints:
        try:
            if method == "GET":
                response = requests.get(url, timeout=5)
            else:
                response = requests.post(url, timeout=5)
            
            if response.status_code == 200:
                print(f"✅ {name} 正常")
            else:
                print(f"❌ {name} 异常: {response.status_code}")
                all_passed = False
                
        except Exception as e:
            print(f"❌ {name} 失败: {e}")
            all_passed = False
    
    return all_passed

if __name__ == "__main__":
    print("开始智能备课助手SaaS平台完整功能测试...")
    print("=" * 60)
    
    # 运行所有测试
    backend_health = test_backend_health()
    frontend_access = test_frontend_access()
    api_endpoints = test_api_endpoints()
    existing_user_login = test_existing_user_login()
    new_user_registration = test_new_user_registration()
    
    print("\n" + "=" * 60)
    print("=== 测试结果汇总 ===")
    print(f"后端健康检查: {'✅ 正常' if backend_health else '❌ 异常'}")
    print(f"前端应用访问: {'✅ 正常' if frontend_access else '❌ 异常'}")
    print(f"API端点测试: {'✅ 正常' if api_endpoints else '❌ 异常'}")
    print(f"现有用户登录: {'✅ 正常' if existing_user_login else '❌ 异常'}")
    print(f"新用户注册: {'✅ 正常' if new_user_registration else '❌ 异常'}")
    
    if all([backend_health, frontend_access, api_endpoints, existing_user_login, new_user_registration]):
        print("\n🎉 所有测试通过！系统完全正常工作。")
        print("\n🔑 测试账号:")
        print("  现有用户: RANJINGFENG / 15185486046AB")
        print("  新用户: testuser_auto / testpass123")
        print("\n🌐 访问地址: http://localhost:3000")
        print("💡 请在浏览器中访问上述地址进行完整的功能测试")
    else:
        print("\n⚠️  存在问题，需要进一步检查。")