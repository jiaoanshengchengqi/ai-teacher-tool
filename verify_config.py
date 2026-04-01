#!/usr/bin/env python3
"""
验证前端配置更新
"""
import os
import re

def check_frontend_config():
    print("=== 前端配置验证 ===")
    
    # 检查API服务文件
    print("\n1. 检查API服务文件:")
    
    # 检查auth.ts
    try:
        with open("src/services/auth.ts", "r", encoding="utf-8") as f:
            auth_content = f.read()
        if "http://localhost:8001" in auth_content:
            print("[成功] auth.ts - API地址已更新为 8001")
        else:
            print("[失败] auth.ts - API地址未更新")
    except Exception as e:
        print(f"[失败] 读取auth.ts文件失败: {e}")
    
    # 检查lessons.ts
    try:
        with open("src/services/lessons.ts", "r", encoding="utf-8") as f:
            lessons_content = f.read()
        if "http://localhost:8001" in lessons_content:
            print("[成功] lessons.ts - API地址已更新为 8001")
        else:
            print("[失败] lessons.ts - API地址未更新")
    except Exception as e:
        print(f"[失败] 读取lessons.ts文件失败: {e}")
    
    # 检查payments.ts
    try:
        with open("src/services/payments.ts", "r", encoding="utf-8") as f:
            payments_content = f.read()
        if "http://localhost:8001" in payments_content:
            print("[成功] payments.ts - API地址已更新为 8001")
        else:
            print("[失败] payments.ts - API地址未更新")
    except Exception as e:
        print(f"[失败] 读取payments.ts文件失败: {e}")
    
    # 检查前端页面价格
    print("\n2. 检查前端页面价格:")
    
    # 检查Subscription.tsx
    try:
        with open("src/pages/Subscription.tsx", "r", encoding="utf-8") as f:
            subscription_content = f.read()
        if "price: 29" in subscription_content and "月付" in subscription_content:
            print("[成功] Subscription.tsx - 专业版价格已更新为29元/月付")
        else:
            print("[失败] Subscription.tsx - 专业版价格未正确更新")
    except Exception as e:
        print(f"[失败] 读取Subscription.tsx文件失败: {e}")
    
    # 检查LessonGenerator.tsx
    try:
        with open("src/pages/LessonGenerator.tsx", "r", encoding="utf-8") as f:
            generator_content = f.read()
        if "3元/次" in generator_content:
            print("[成功] LessonGenerator.tsx - 按次付费价格已更新为3元/次")
        else:
            print("[失败] LessonGenerator.tsx - 按次付费价格未正确更新")
    except Exception as e:
        print(f"[失败] 读取LessonGenerator.tsx文件失败: {e}")
    
    print("\n3. 服务状态:")
    print("前端服务地址: http://localhost:3000")
    print("后端服务地址: http://127.0.0.1:8001")
    print("API文档地址: http://127.0.0.1:8001/docs")
    
    print("\n4. 测试建议:")
    print("- 访问 http://localhost:3000 查看前端页面")
    print("- 在「生成教案」页面确认价格显示为「3元/次」")
    print("- 在「订阅」页面确认价格显示为「29元/月付」")
    print("- 测试「生成教案→付费」功能，确认能正常调用后端支付接口")

if __name__ == "__main__":
    check_frontend_config()