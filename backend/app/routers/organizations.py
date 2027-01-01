from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from app.database import get_db
from app.security import get_current_user
from app.models.organization import Organization

router = APIRouter(prefix="/organizations", tags=["Organizations"])

class OrganizationCreate(BaseModel):
    name: str
    city: str | None = None

@router.post("/")
def create_organization(
    org_data: OrganizationCreate,
    current_user_id: int = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    new_org = Organization(
        name=org_data.name,
        city=org_data.city
    )
    db.add(new_org)
    db.commit()
    db.refresh(new_org)
    return new_org