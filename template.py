from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class TemplateBase(BaseModel):
    name: str
    grade: str
    subject: str
    lesson_type: str
    content: str
    is_public: bool = False
    price: float = 0.0
    category: str = "custom"
    tags: Optional[List[str]] = None

class TemplateCreate(TemplateBase):
    pass

class TemplateUpdate(BaseModel):
    name: Optional[str] = None
    content: Optional[str] = None
    is_public: Optional[bool] = None
    price: Optional[float] = None
    category: Optional[str] = None
    tags: Optional[List[str]] = None

class Template(TemplateBase):
    id: int
    author_id: int
    download_count: int
    rating: float
    review_count: int
    is_active: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class TemplateList(BaseModel):
    id: int
    name: str
    grade: str
    subject: str
    lesson_type: str
    author_name: str
    price: float
    download_count: int
    rating: float
    review_count: int
    created_at: datetime

class TemplateReviewBase(BaseModel):
    rating: int
    comment: Optional[str] = None

class TemplateReviewCreate(TemplateReviewBase):
    template_id: int

class TemplateReview(TemplateReviewBase):
    id: int
    template_id: int
    user_id: int
    created_at: datetime

    class Config:
        from_attributes = True