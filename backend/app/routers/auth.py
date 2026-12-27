from fastapi import APIRouter , HTTPException , status , Depends
from sqlalchemy.orm import Session
from app.schema.user import UserOut, UserCreate
from app.database import get_db
from app.models.user import User
from app.security import hashing_password

router=APIRouter(prefix="/auth")

@router.post("/login")
def login():

    return {"message":"this is login page"}


@router.post("/logout")
def logout():

    return {"message":"logout page"}


@router.post("/register" , response_model=UserOut , status_code=status.HTTP_201_CREATED)
def register(user_data:UserCreate , db:Session=Depends(get_db) ):

    #check if user exist in database
     exist_user= db.query(User).filter(User.email==user_data.email).first()

     if exist_user:
      raise HTTPException(
          status_code=status.HTTP_400_BAD_REQUEST,
          detail="email already")


     #new user

     new_user=User(
        email=user_data.email,
       hashed_password=hashing_password(user_data.password),
       full_name=user_data.full_name
         
     )

     db.add(new_user)
     db.commit()
     db.refresh(new_user)

     return new_user
