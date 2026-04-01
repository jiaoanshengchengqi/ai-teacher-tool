from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime

class UserBase(BaseModel):
    username: str
    email: EmailStr
    full_name: Optional[str] = None
    school_id: Optional[int] = None
    department: Optional[str] = None
    phone: Optional[str] = None

class UserCreate(UserBase):
    password: str

class UserUpdate(BaseModel):
    full_name: Optional[str] = None
    school_id: Optional[int] = None
    department: Optional[str] = None
    phone: Optional[str] = None
    avatar_url: Optional[str] = None

class User(UserBase):
    id: int
    role: str
    subscription_type: str
    subscription_expires_at: Optional[datetime] = None
    credits: int
    is_active: bool
    email_verified: bool
    created_at: datetime
    updated_at: datetime
    free_uses: int  # 新增：剩余免费次数
    is_monthly_member: bool  # 新增：是否包月会员
    balance: float  # 新增：余额

    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str
    user: User

class TokenData(BaseModel):
    username: Optional[str] = None