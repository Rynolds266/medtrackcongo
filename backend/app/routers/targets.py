from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.healthcare_target import HealthcareTarget
from pydantic import BaseModel
from app.security import get_current_user


router=APIRouter(prefix="/targets" , tags=["Targets"])

class TargetCreate(BaseModel):
    organization_id:int
    name: str
    target_type: str
    specialty: str | None = None
    address: str | None = None
    latitude: float
    longitude: float

@router.post("/")
def create_tareget( target_data:TargetCreate,current_userid:int=Depends(get_current_user) ,db:Session=Depends(get_db)):

    new_target=HealthcareTarget(
        organization_id=target_data.organization_id,
        name=target_data.name,
        target_type=target_data.target_type,
        specialty=target_data.specialty,
        address=target_data.address,
        latitude=target_data.latitude,
        longitude=target_data.longitude
    )

    db.add(new_target)
    db.commit()
    db.refresh(new_target)

    return new_target


