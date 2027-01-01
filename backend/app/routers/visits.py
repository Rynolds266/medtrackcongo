from fastapi import APIRouter , Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.visit import Visit 
from app.security import get_current_user
from pydantic import BaseModel
from app.models.healthcare_target import HealthcareTarget 
from fastapi import HTTPException

router=APIRouter(prefix="/visits")

@router.get("/")
def get_my_visits(get_current_user_id:int=Depends(get_current_user), db:Session=Depends(get_db)):
    visits=db.query(Visit).filter(Visit.delegate_id==get_current_user_id).all()

    return visits

class VisitCreate(BaseModel):
    target_id: int
    notes: str | None = None

@router.post("/")
def create_visit(
    visit_data: VisitCreate,
    current_user_id: int = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    target = db.query(HealthcareTarget).filter(HealthcareTarget.id == visit_data.target_id).first()
    if not target:
        raise HTTPException(status_code=404, detail="Healthcare target not found")

    new_visit = Visit(
        organization_id=target.organization_id,
        delegate_id=current_user_id,
        target_id=visit_data.target_id,
        status="in_progress",
        notes=visit_data.notes
    )
    db.add(new_visit)
    db.commit()
    db.refresh(new_visit)
    return new_visit