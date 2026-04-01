from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class PaymentBase(BaseModel):
    payment_type: str
    amount: float
    description: str
    subscription_type: Optional[str] = None

class PaymentCreate(PaymentBase):
    pass

class Payment(PaymentBase):
    id: int
    user_id: int
    payment_id: str
    currency: str
    status: str
    credits_earned: int
    created_at: datetime
    completed_at: Optional[datetime] = None

    class Config:
        from_attributes = True

class PaymentResponse(BaseModel):
    id: int
    payment_type: str
    amount: float
    description: str
    status: str
    payment_url: Optional[str] = None
    qr_code: Optional[str] = None
    created_at: datetime

class WechatPaymentRequest(BaseModel):
    order_id: str
    amount: float
    description: str

class AlipayPaymentRequest(BaseModel):
    order_id: str
    amount: float
    description: str

class StripePaymentRequest(BaseModel):
    order_id: str
    amount: float
    description: str