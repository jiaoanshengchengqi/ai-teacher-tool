from sqlalchemy.orm import Session
from sqlalchemy import desc
from datetime import datetime, timedelta
from decimal import Decimal
import uuid
import hashlib
import json
from app.models import Payment as PaymentModel
from app.schemas import PaymentResponse, WechatPaymentRequest, AlipayPaymentRequest, StripePaymentRequest

class PaymentService:
    def __init__(self, db: Session):
        self.db = db
    
    def create_wechat_order(self, user_id: int, order_id: str, amount: Decimal, description: str) -> PaymentResponse:
        """创建微信支付订单"""
        # 检查订单是否已存在
        existing_order = self.db.query(PaymentModel).filter(PaymentModel.payment_id == order_id).first()
        if existing_order:
            raise ValueError("订单已存在")
        
        # 创建支付记录
        payment = PaymentModel(
            user_id=user_id,
            payment_type="wechat",
            payment_id=order_id,
            amount=amount,
            description=description,
            status="pending"
        )
        
        self.db.add(payment)
        self.db.commit()
        self.db.refresh(payment)
        
        # 生成微信支付参数（这里简化处理）
        wechat_params = {
            "appid": "wx_app_id",  # 实际应用中从配置获取
            "mch_id": "merchant_id",  # 实际应用中从配置获取
            "prepay_id": f"prepay_{uuid.uuid4().hex[:16]}",
            "package": "Sign=WXPay",
            "nonce_str": uuid.uuid4().hex[:32],
            "timestamp": int(datetime.now().timestamp()),
            "sign_type": "MD5"
        }
        
        # 生成签名（简化处理）
        sign_string = "&".join([f"{k}={v}" for k, v in sorted(wechat_params.items()) if v])
        sign_string += "&key=your_wechat_key"  # 实际应用中从配置获取
        wechat_params["pay_sign"] = hashlib.md5(sign_string.encode()).hexdigest().upper()
        
        return PaymentResponse(
            payment_id=payment.id,
            order_id=order_id,
            amount=amount,
            payment_type="wechat",
            status="pending",
            qr_code=f"weixin://wxpay/bizpayurl?pr={uuid.uuid4().hex}",
            wechat_params=wechat_params
        )
    
    def create_alipay_order(self, user_id: int, order_id: str, amount: Decimal, description: str) -> PaymentResponse:
        """创建支付宝订单"""
        # 检查订单是否已存在
        existing_order = self.db.query(PaymentModel).filter(PaymentModel.payment_id == order_id).first()
        if existing_order:
            raise ValueError("订单已存在")
        
        # 创建支付记录
        payment = PaymentModel(
            user_id=user_id,
            payment_type="alipay",
            payment_id=order_id,
            amount=amount,
            description=description,
            status="pending"
        )
        
        self.db.add(payment)
        self.db.commit()
        self.db.refresh(payment)
        
        # 生成支付宝支付参数（这里简化处理）
        alipay_params = {
            "app_id": "app_id",  # 实际应用中从配置获取
            "method": "alipay.trade.page.pay",
            "charset": "utf-8",
            "sign_type": "RSA2",
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "version": "1.0",
            "notify_url": "http://your-domain.com/api/payments/alipay/notify",
            "biz_content": json.dumps({
                "out_trade_no": order_id,
                "total_amount": str(amount),
                "subject": description,
                "product_code": "FAST_INSTANT_TRADE_PAY"
            })
        }
        
        # 生成签名（简化处理）
        sign_string = "&".join([f"{k}={v}" for k, v in sorted(alipay_params.items()) if v])
        sign_string += "&private_key=your_alipay_private_key"  # 实际应用中从配置获取
        alipay_params["sign"] = hashlib.md5(sign_string.encode()).hexdigest()
        
        return PaymentResponse(
            payment_id=payment.id,
            order_id=order_id,
            amount=amount,
            payment_type="alipay",
            status="pending",
            qr_code=f"alipays://platformapi/startapp?saId=10000007&qrcode=https://qr.alipay.com/tsx{uuid.uuid4().hex[:16]}",
            alipay_params=alipay_params
        )
    
    def create_stripe_order(self, user_id: int, order_id: str, amount: Decimal, description: str) -> PaymentResponse:
        """创建Stripe支付订单"""
        # 检查订单是否已存在
        existing_order = self.db.query(PaymentModel).filter(PaymentModel.payment_id == order_id).first()
        if existing_order:
            raise ValueError("订单已存在")
        
        # 创建支付记录
        payment = PaymentModel(
            user_id=user_id,
            payment_type="stripe",
            payment_id=order_id,
            amount=amount,
            description=description,
            status="pending"
        )
        
        self.db.add(payment)
        self.db.commit()
        self.db.refresh(payment)
        
        # 生成Stripe支付参数（这里简化处理）
        stripe_params = {
            "client_secret": "stripe_secret_key",  # 实际应用中从配置获取
            "amount": int(amount * 100),  # Stripe使用分为单位
            "currency": "cny",
            "description": description,
            "payment_method_types": ["alipay", "wechat_pay"]
        }
        
        return PaymentResponse(
            payment_id=payment.id,
            order_id=order_id,
            amount=amount,
            payment_type="stripe",
            status="pending",
            client_secret=stripe_params["client_secret"],
            stripe_params=stripe_params
        )
    
    def handle_wechat_callback(self, data: dict) -> dict:
        """处理微信支付回调"""
        # 验证签名（简化处理）
        if data.get("return_code") != "SUCCESS":
            raise ValueError("微信支付失败")
        
        payment_id = data.get("out_trade_no")
        payment = self.db.query(PaymentModel).filter(PaymentModel.payment_id == payment_id).first()
        if not payment:
            raise ValueError("订单不存在")
        
        # 更新支付状态
        payment.status = "completed"
        payment.completed_at = datetime.now()
        
        # 根据支付类型发放积分
        if payment.payment_type == "wechat":
            if payment.amount >= Decimal("19.9"):
                payment.credits_earned = 10
            elif payment.amount >= Decimal("99"):
                payment.credits_earned = 100
                payment.subscription_type = "monthly"
                payment.subscription_expires_at = datetime.now() + timedelta(days=30)
        
        self.db.commit()
        
        return {"status": "success", "payment_id": payment.id}
    
    def handle_alipay_callback(self, data: dict) -> dict:
        """处理支付宝支付回调"""
        # 验证签名（简化处理）
        if data.get("trade_status") != "TRADE_SUCCESS":
            raise ValueError("支付宝支付失败")
        
        payment_id = data.get("out_trade_no")
        payment = self.db.query(PaymentModel).filter(PaymentModel.payment_id == payment_id).first()
        if not payment:
            raise ValueError("订单不存在")
        
        # 更新支付状态
        payment.status = "completed"
        payment.completed_at = datetime.now()
        
        # 根据支付类型发放积分
        if payment.payment_type == "alipay":
            if payment.amount >= Decimal("19.9"):
                payment.credits_earned = 10
            elif payment.amount >= Decimal("99"):
                payment.credits_earned = 100
                payment.subscription_type = "monthly"
                payment.subscription_expires_at = datetime.now() + timedelta(days=30)
        
        self.db.commit()
        
        return {"status": "success", "payment_id": payment.id}
    
    def handle_stripe_callback(self, data: dict) -> dict:
        """处理Stripe支付回调"""
        # 验证签名（简化处理）
        if data.get("type") != "charge.succeeded":
            raise ValueError("Stripe支付失败")
        
        payment_id = data.get("data", {}).get("object", {}).get("metadata", {}).get("order_id")
        payment = self.db.query(PaymentModel).filter(PaymentModel.payment_id == payment_id).first()
        if not payment:
            raise ValueError("订单不存在")
        
        # 更新支付状态
        payment.status = "completed"
        payment.completed_at = datetime.now()
        
        # 根据支付类型发放积分
        if payment.payment_type == "stripe":
            if payment.amount >= Decimal("19.9"):
                payment.credits_earned = 10
            elif payment.amount >= Decimal("99"):
                payment.credits_earned = 100
                payment.subscription_type = "monthly"
                payment.subscription_expires_at = datetime.now() + timedelta(days=30)
        
        self.db.commit()
        
        return {"status": "success", "payment_id": payment.id}
    
    def get_payment_history(self, user_id: int) -> list:
        """获取用户支付历史"""
        payments = self.db.query(PaymentModel).filter(
            PaymentModel.user_id == user_id
        ).order_by(desc(PaymentModel.created_at)).all()
        
        return payments
    
    def process_monthly_subscription(self, user_id: int, payment_id: str) -> dict:
        """处理包月会员激活"""
        # 查找支付记录
        payment = self.db.query(PaymentModel).filter(
            PaymentModel.payment_id == payment_id,
            PaymentModel.user_id == user_id,
            PaymentModel.status == "completed"
        ).first()
        
        if not payment:
            raise ValueError("支付记录不存在或未完成")
        
        # 查找用户
        from app.models import User as UserModel
        user = self.db.query(UserModel).filter(UserModel.id == user_id).first()
        if not user:
            raise ValueError("用户不存在")
        
        # 激活包月会员（30天）
        user.is_monthly_member = True
        user.subscription_type = "monthly"
        user.subscription_expires_at = datetime.now() + timedelta(days=30)
        
        # 更新支付记录
        payment.subscription_type = "monthly"
        payment.status = "completed"
        
        self.db.commit()
        
        return {
            "status": "success",
            "message": "包月会员激活成功",
            "expires_at": user.subscription_expires_at.isoformat(),
            "free_uses": "无限",
            "balance": float(user.balance)
        }