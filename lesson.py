from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class LessonPlanBase(BaseModel):
    grade: str
    subject: str
    topic: str
    period: str
    lesson_type: str
    content: Optional[str] = None
    template_id: Optional[int] = None
    is_public: bool = False
    tags: Optional[List[str]] = None

class LessonPlanCreate(LessonPlanBase):
    pass

class LessonPlanUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    is_public: Optional[bool] = None
    tags: Optional[List[str]] = None
    status: Optional[str] = None

class LessonPlan(LessonPlanBase):
    id: int
    user_id: int
    title: str
    word_file_url: Optional[str] = None
    pdf_file_url: Optional[str] = None
    status: str
    view_count: int
    like_count: int
    metadata: Optional[dict] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class LessonPlanList(BaseModel):
    id: int
    title: str
    grade: str
    subject: str
    topic: str
    created_at: datetime
    view_count: int
    like_count: int

class LessonGenerateRequest(BaseModel):
    grade: str
    subject: str
    topic: str
    period: str
    lesson_type: str
    template_id: Optional[int] = None
    use_ai_enhance: bool = False