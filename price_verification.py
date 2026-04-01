#!/usr/bin/env python3
"""
验证支付接口价格更新
"""
import json

def test_payment_prices():
    print("=== 支付接口价格验证 ===")
    
    # 测试按次付费接口
    print("\n1. 测试按次付费接口:")
    try:
        import urllib.request
        response = urllib.request.urlopen("http://127.0.0.1:8001/docs")
        if response.getcode() == 200:
            print("✅ API文档可访问: http://127.0.0.1:8001/docs")
        else:
            print("❌ API文档访问失败")
    except Exception as e:
        print(f"❌ 无法连接到服务: {e}")
    
    # 检查源代码中的价格
    print("\n2. 检查源代码中的价格:")
    with open("app/api/payments.py", "r", encoding="utf-8") as f:
        content = f.read()
        
    if 'Decimal("3.0")' in content:
        print("✅ 按次付费价格已更新为 3.0 元")
    else:
        print("❌ 按次付费价格未正确更新")
        
    if 'Decimal("29.0")' in content:
        print("✅ 包月订阅价格已更新为 29.0 元")
    else:
        print("❌ 包月订阅价格未正确更新")
    
    print("\n3. 服务状态:")
    print("🚀 服务运行地址: http://127.0.0.1:8001")
    print("📚 API文档地址: http://127.0.0.1:8001/docs")
    print("🔍 请访问 API文档页面查看 /api/payments/one-time 和 /api/payments/subscribe 接口")

if __name__ == "__main__":
    test_payment_prices()