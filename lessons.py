from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from app.database import get_db
from app.schemas import (
    LessonPlanCreate, LessonPlanUpdate, LessonPlanList, LessonPlan,
    LessonGenerateRequest
)
from app.models import User as UserModel
from app.models import LessonPlan as LessonPlanModel
from app.services.lesson_service import LessonService
from app.api.auth import get_current_user

router = APIRouter(prefix="/api/lessons", tags=["教案管理"])

@router.post("/generate", response_model=dict)
async def generate_lesson(
    request: LessonGenerateRequest,
    current_user: UserModel = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """生成教案"""
    lesson_service = LessonService(db)
    
    try:
        result = lesson_service.generate_lesson_plan(
            user_id=current_user.id,
            grade=request.grade,
            subject=request.subject,
            topic=request.topic,
            period=request.period,
            lesson_type=request.lesson_type,
            template_id=request.template_id,
            use_ai_enhance=request.use_ai_enhance
        )
        return result
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )

@router.get("/", response_model=List[LessonPlanList])
async def get_lesson_plans(
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    subject: Optional[str] = Query(None),
    grade: Optional[str] = Query(None),
    current_user: UserModel = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """获取教案列表"""
    query = db.query(LessonPlanModel).filter(LessonPlanModel.user_id == current_user.id)
    
    if subject:
        query = query.filter(LessonPlanModel.subject == subject)
    if grade:
        query = query.filter(LessonPlanModel.grade == grade)
    
    lesson_plans = query.offset(skip).limit(limit).all()
    
    return lesson_plans

@router.get("/{lesson_id}", response_model=LessonPlan)
async def get_lesson_plan(
    lesson_id: int,
    current_user: UserModel = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """获取教案详情"""
    lesson_plan = db.query(LessonPlanModel).filter(
        LessonPlanModel.id == lesson_id,
        LessonPlanModel.user_id == current_user.id
    ).first()
    
    if not lesson_plan:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="教案不存在"
        )
    
    # 增加浏览次数
    lesson_plan.view_count += 1
    db.commit()
    
    return lesson_plan

@router.put("/{lesson_id}", response_model=LessonPlan)
async def update_lesson_plan(
    lesson_id: int,
    lesson_update: LessonPlanUpdate,
    current_user: UserModel = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """更新教案"""
    lesson_plan = db.query(LessonPlan).filter(
        LessonPlan.id == lesson_id,
        LessonPlan.user_id == current_user.id
    ).first()
    
    if not lesson_plan:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="教案不存在"
        )
    
    for field, value in lesson_update.dict(exclude_unset=True).items():
        setattr(lesson_plan, field, value)
    
    db.commit()
    db.refresh(lesson_plan)
    return lesson_plan

@router.delete("/{lesson_id}")
async def delete_lesson_plan(
    lesson_id: int,
    current_user: UserModel = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """删除教案"""
    lesson_plan = db.query(LessonPlan).filter(
        LessonPlan.id == lesson_id,
        LessonPlan.user_id == current_user.id
    ).first()
    
    if not lesson_plan:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="教案不存在"
        )
    
    db.delete(lesson_plan)
    db.commit()
    
    return {"message": "教案删除成功"}

@router.post("/{lesson_id}/publish")
async def publish_lesson_plan(
    lesson_id: int,
    current_user: UserModel = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """发布教案"""
    lesson_plan = db.query(LessonPlan).filter(
        LessonPlan.id == lesson_id,
        LessonPlan.user_id == current_user.id
    ).first()
    
    if not lesson_plan:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="教案不存在"
        )
    
    lesson_plan.is_public = True
    lesson_plan.status = "published"
    db.commit()
    
    return {"message": "教案发布成功"}

@router.post("/{lesson_id}/like")
async def like_lesson_plan(
    lesson_id: int,
    current_user: UserModel = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """点赞教案"""
    lesson_plan = db.query(LessonPlan).filter(LessonPlan.id == lesson_id).first()
    
    if not lesson_plan:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="教案不存在"
        )
    
    lesson_plan.like_count += 1
    db.commit()
    
    return {"message": "点赞成功", "like_count": lesson_plan.like_count}