from fastapi import APIRouter , Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.visit import Visit
from app.security import get_current_user

router=APIRouter(prefix="/visits")

@router.get("/")
def get_my_visits(get_current_user_id:int=Depends(get_current_user), db:Session=Depends(get_db)):
    visits=db.query(Visit).filter(Visit.delegate_id==get_current_user_id).all()

    return visits