from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from app.database import get_db
from app.schemas import (
    Template, TemplateCreate, TemplateUpdate, TemplateList,
    TemplateReview, TemplateReviewCreate
)
from app.models import User as UserModel, Template as TemplateModel
from app.api.auth import get_current_user

router = APIRouter(prefix="/api/templates", tags=["模板管理"])

@router.get("/", response_model=List[TemplateList])
async def get_templates(
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    subject: Optional[str] = Query(None),
    grade: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    current_user: UserModel = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """获取模板列表"""
    query = db.query(TemplateModel).filter(TemplateModel.is_active == True)
    
    if subject:
        query = query.filter(TemplateModel.subject == subject)
    if grade:
        query = query.filter(TemplateModel.grade == grade)
    if category:
        query = query.filter(TemplateModel.category == category)
    
    templates = query.offset(skip).limit(limit).all()
    return templates

@router.get("/{template_id}", response_model=Template)
async def get_template(
    template_id: int,
    current_user: UserModel = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """获取模板详情"""
    template = db.query(TemplateModel).filter(
        TemplateModel.id == template_id,
        TemplateModel.is_active == True
    ).first()
    
    if not template:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="模板不存在"
        )
    
    return template

@router.post("/", response_model=Template)
async def create_template(
    template: TemplateCreate,
    current_user: UserModel = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """创建模板"""
    db_template = TemplateModel(
        name=template.name,
        grade=template.grade,
        subject=template.subject,
        lesson_type=template.lesson_type,
        content=template.content,
        author_id=current_user.id,
        is_public=template.is_public,
        price=template.price,
        category=template.category,
        tags=template.tags
    )
    
    db.add(db_template)
    db.commit()
    db.refresh(db_template)
    
    return db_template

@router.put("/{template_id}", response_model=Template)
async def update_template(
    template_id: int,
    template_update: TemplateUpdate,
    current_user: UserModel = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """更新模板"""
    template = db.query(TemplateModel).filter(
        TemplateModel.id == template_id,
        TemplateModel.author_id == current_user.id
    ).first()
    
    if not template:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="模板不存在"
        )
    
    for field, value in template_update.dict(exclude_unset=True).items():
        setattr(template, field, value)
    
    db.commit()
    db.refresh(template)
    return template

@router.delete("/{template_id}")
async def delete_template(
    template_id: int,
    current_user: UserModel = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """删除模板"""
    template = db.query(TemplateModel).filter(
        TemplateModel.id == template_id,
        TemplateModel.author_id == current_user.id
    ).first()
    
    if not template:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="模板不存在"
        )
    
    template.is_active = False
    db.commit()
    
    return {"message": "模板删除成功"}

@router.post("/{template_id}/download")
async def download_template(
    template_id: int,
    current_user: UserModel = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """下载模板"""
    template = db.query(TemplateModel).filter(
        TemplateModel.id == template_id,
        TemplateModel.is_active == True
    ).first()
    
    if not template:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="模板不存在"
        )
    
    # 检查是否需要付费
    if template.price > 0:
        # 这里应该添加支付逻辑
        pass
    
    # 增加下载次数
    template.download_count += 1
    db.commit()
    
    return {"message": "模板下载成功", "download_count": template.download_count}

@router.post("/{template_id}/reviews", response_model=TemplateReview)
async def create_template_review(
    template_id: int,
    review: TemplateReviewCreate,
    current_user: UserModel = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """创建模板评价"""
    template = db.query(TemplateModel).filter(
        TemplateModel.id == template_id,
        TemplateModel.is_active == True
    ).first()
    
    if not template:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="模板不存在"
        )
    
    # 检查是否已经评价过
    existing_review = db.query(TemplateReview).filter(
        TemplateReview.template_id == template_id,
        TemplateReview.user_id == current_user.id
    ).first()
    
    if existing_review:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="您已经评价过该模板"
        )
    
    db_review = TemplateReview(
        template_id=template_id,
        user_id=current_user.id,
        rating=review.rating,
        comment=review.comment
    )
    
    db.add(db_review)
    db.commit()
    db.refresh(db_review)
    
    # 更新模板评分
    reviews = db.query(TemplateReview).filter(TemplateReview.template_id == template_id).all()
    if reviews:
        avg_rating = sum(r.rating for r in reviews) / len(reviews)
        template.rating = round(avg_rating, 2)
        template.review_count = len(reviews)
        db.commit()
    
    return db_review

@router.get("/{template_id}/reviews", response_model=List[TemplateReview])
async def get_template_reviews(
    template_id: int,
    current_user: UserModel = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """获取模板评价"""
    template = db.query(TemplateModel).filter(
        TemplateModel.id == template_id,
        TemplateModel.is_active == True
    ).first()
    
    if not template:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="模板不存在"
        )
    
    reviews = db.query(TemplateReview).filter(
        TemplateReview.template_id == template_id
    ).order_by(TemplateReview.created_at.desc()).all()
    
    return reviews