from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.crud import save_complaint

from app.schemas.complaint import (
    ComplaintRequest,
    ComplaintEditRequest,
)
from app.services.groq_service import (
    extract_complaint,
    edit_complaint,
)

router = APIRouter()


@router.post("/log")
def log_complaint(request: ComplaintRequest):

    return extract_complaint(request.prompt)

@router.post("/edit")
def edit_existing_complaint(request: ComplaintEditRequest):
    return edit_complaint(
        request.complaint,
        request.instruction
    )
    
@router.post("/save")
def save_current_complaint(
    complaint: dict,
    db: Session = Depends(get_db),
):
    return save_complaint(db, complaint)