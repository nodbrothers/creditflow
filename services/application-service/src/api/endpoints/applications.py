from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from uuid import UUID

from src.database.session import get_db
from src.schemas.application import ApplicationCreate, ApplicationResponse
from src.models.application import Application

router = APIRouter()

@router.post(
    "/applications",
    response_model=ApplicationResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create new credit application"
)
async def create_application(
    application: ApplicationCreate,
    db: Session = Depends(get_db)
):
    try:
        # Создаем заявку в базе данных
        db_application = Application(**application.dict())
        db.add(db_application)
        db.commit()
        db.refresh(db_application)
        
        return ApplicationResponse(
            id=db_application.id,
            status=db_application.status,
            created_at=db_application.created_at
        )
        
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to create application: {str(e)}"
        )

@router.get(
    "/applications/{application_id}",
    response_model=ApplicationResponse,
    summary="Get application status"
)
async def get_application(
    application_id: UUID,
    db: Session = Depends(get_db)
):
    application = db.query(Application).filter(Application.id == application_id).first()
    
    if not application:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Application not found"
        )
    
    return application