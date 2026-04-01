from pydantic_settings import BaseSettings
from typing import Optional
import os

class Settings(BaseSettings):
    # 应用配置
    app_name: str = "智能备课助手"
    app_version: str = "1.0.0"
    debug: bool = False
    environment: str = "development"
    secret_key: str = "your-secret-key-here"
    
    # 数据库配置
    database_url: str = "postgresql://user:password@localhost:5432/lesson_db"
    redis_url: str = "redis://localhost:6379"
    
    # AI服务配置
    openai_api_key: Optional[str] = None
    enable_ai_enhance: bool = False
    
    # 支付配置
    wechat_app_id: Optional[str] = None
    wechat_mch_id: Optional[str] = None
    wechat_api_key: Optional[str] = None
    wechat_notify_url: Optional[str] = None
    
    alipay_app_id: Optional[str] = None
    alipay_private_key: Optional[str] = None
    alipay_public_key: Optional[str] = None
    
    stripe_secret_key: Optional[str] = None
    stripe_webhook_secret: Optional[str] = None
    
    # 邮件配置
    smtp_host: Optional[str] = None
    smtp_port: int = 587
    smtp_user: Optional[str] = None
    smtp_password: Optional[str] = None
    
    # 文件配置
    upload_dir: str = "uploads"
    max_file_size: int = 10485760  # 10MB
    
    # 监控配置
    sentry_dsn: Optional[str] = None
    prometheus_enabled: bool = True
    
    class Config:
        env_file = ".env"
        case_sensitive = False

settings = Settings()