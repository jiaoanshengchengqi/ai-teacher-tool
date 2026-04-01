#!/usr/bin/env python3
"""
模拟完整的登录和注册流程测试
"""
import requests
import json

def test_complete_flow():
    """测试完整的登录和注册流程"""
    print("=== 开始完整流程测试 ===")
    
    # 1. 测试现有用户登录
    print("\n1. 测试现有用户登录...")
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
            print(f"   用户名: {result['user']['username']}")
            print(f"   用户ID: {result['user']['id']}")
            print(f"   积分: {result['user']['credits']}")
            print(f"   Token: {result['access_token'][:50]}...")
        else:
            print(f"❌ 现有用户登录失败: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ 现有用户登录失败: {e}")
        return False
    
    # 2. 测试新用户注册
    print("\n2. 测试新用户注册...")
    new_user = {
        "username": "openclaw_test",
        "email": "openclaw_test@example.com",
        "password": "openclaw123",
        "confirmPassword": "openclaw123"
    }
    
    try:
        response = requests.post(
            "http://127.0.0.1:8001/api/auth/register",
            json=new_user,
            timeout=5
        )
        
        if response.status_code == 200:
            result = response.json()
            print("✅ 新用户注册成功")
            print(f"   用户名: {result['user']['username']}")
            print(f"   用户ID: {result['user']['id']}")
            print(f"   积分: {result['user']['credits']}")
            print(f"   注册时间: {result['user']['created_at']}")
        else:
            print(f"❌ 新用户注册失败: {response.status_code}")
            print(f"   错误信息: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ 新用户注册失败: {e}")
        return False
    
    # 3. 测试新用户登录
    print("\n3. 测试新用户登录...")
    try:
        response = requests.post(
            "http://127.0.0.1:8001/api/auth/login",
            params={
                "username": new_user["username"],
                "password": new_user["password"]
            },
            timeout=5
        )
        
        if response.status_code == 200:
            result = response.json()
            print("✅ 新用户登录成功")
            print(f"   用户名: {result['user']['username']}")
            print(f"   用户ID: {result['user']['id']}")
            print(f"   积分: {result['user']['credits']}")
            print(f"   Token: {result['access_token'][:50]}...")
        else:
            print(f"❌ 新用户登录失败: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ 新用户登录失败: {e}")
        return False
    
    # 4. 测试获取当前用户信息
    print("\n4. 测试获取当前用户信息...")
    try:
        # 使用新用户的token
        token = response.json()['access_token']
        headers = {
            'Authorization': f'Bearer {token}'
        }
        
        response = requests.get(
            "http://127.0.0.1:8001/api/auth/me",
            headers=headers,
            timeout=5
        )
        
        if response.status_code == 200:
            result = response.json()
            print("✅ 获取当前用户信息成功")
            print(f"   用户名: {result['username']}")
            print(f"   用户ID: {result['id']}")
            print(f"   邮箱: {result['email']}")
        else:
            print(f"❌ 获取当前用户信息失败: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ 获取当前用户信息失败: {e}")
        return False
    
    print("\n=== 完整流程测试成功 ===")
    return True

if __name__ == "__main__":
    success = test_complete_flow()
    
    if success:
        print("\n🎉 所有测试通过！系统完全正常工作。")
        print("\n🔑 可用测试账号:")
        print("  现有用户: RANJINGFENG / 15185486046AB")
        print("  新用户: openclaw_test / openclaw123")
        print("\n🌐 访问地址: http://localhost:3000")
        print("💡 请在浏览器中访问上述地址进行完整的功能测试")
    else:
        print("\n⚠️  测试失败，需要进一步检查。")