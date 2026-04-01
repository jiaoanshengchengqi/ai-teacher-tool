from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from decimal import Decimal
from datetime import datetime, timedelta
from app.database import get_db
from app.schemas import PaymentResponse, WechatPaymentRequest, AlipayPaymentRequest, StripePaymentRequest
from app.services.payment_service import PaymentService
from app.models import User as UserModel, Payment as PaymentModel
from app.api.auth import get_current_user

router = APIRouter(prefix="/api/payments", tags=["支付管理"])

@router.post("/wechat", response_model=PaymentResponse)
async def create_wechat_payment(
    request: WechatPaymentRequest,
    current_user: UserModel = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """创建微信支付订单"""
    payment_service = PaymentService(db)
    
    try:
        result = payment_service.create_wechat_order(
            user_id=current_user.id,
            order_id=request.order_id,
            amount=request.amount,
            description=request.description
        )
        return result
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )

@router.post("/alipay", response_model=PaymentResponse)
async def create_alipay_payment(
    request: AlipayPaymentRequest,
    current_user: UserModel = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """创建支付宝订单"""
    payment_service = PaymentService(db)
    
    try:
        result = payment_service.create_alipay_order(
            user_id=current_user.id,
            order_id=request.order_id,
            amount=request.amount,
            description=request.description
        )
        return result
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )

@router.post("/stripe", response_model=PaymentResponse)
async def create_stripe_payment(
    request: StripePaymentRequest,
    current_user: UserModel = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """创建Stripe订单"""
    payment_service = PaymentService(db)
    
    try:
        result = payment_service.create_stripe_order(
            user_id=current_user.id,
            order_id=request.order_id,
            amount=request.amount,
            description=request.description
        )
        return result
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )

@router.post("/subscribe", response_model=PaymentResponse)
async def create_subscription_payment(
    payment_type: str = "wechat",
    current_user: UserModel = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """包月订阅（19.9元/月）"""
    payment_service = PaymentService(db)
    
    # 生成订单ID
    order_id = f"SUB_{current_user.id}_{int(datetime.now().timestamp())}"
    
    try:
        if payment_type == "wechat":
            result = payment_service.create_wechat_order(
                user_id=current_user.id,
                order_id=order_id,
                amount=Decimal("19.9"),
                description="智能备课助手月度会员"
            )
        elif payment_type == "alipay":
            result = payment_service.create_alipay_order(
                user_id=current_user.id,
                order_id=order_id,
                amount=Decimal("19.9"),
                description="智能备课助手月度会员"
            )
        elif payment_type == "stripe":
            result = payment_service.create_stripe_order(
                user_id=current_user.id,
                order_id=order_id,
                amount=Decimal("19.9"),
                description="智能备课助手月度会员"
            )
        else:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="不支持的支付方式"
            )
        
        return result
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )

@router.post("/activate-monthly")
async def activate_monthly_subscription(
    payment_id: str,
    current_user: UserModel = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """激活包月会员"""
    payment_service = PaymentService(db)
    
    try:
        # 验证支付并激活会员
        result = payment_service.process_monthly_subscription(
            user_id=current_user.id,
            payment_id=payment_id
        )
        return result
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )

@router.get("/balance")
async def get_user_balance(
    current_user: UserModel = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """获取用户余额"""
    return {
        "balance": float(current_user.balance),
        "free_uses": current_user.free_uses,
        "is_monthly_member": current_user.is_monthly_member
    }