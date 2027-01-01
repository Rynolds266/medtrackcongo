from fastapi import APIRouter , HTTPException , status , Depends
from sqlalchemy.orm import Session
from app.schema.user import UserOut, UserCreate , LoginRequest
from app.database import get_db
from app.models.user import User
from app.security import hashing_password , create_access_token , verify_password , get_current_user
from fastapi.security import OAuth2PasswordRequestForm



router=APIRouter(prefix="/auth")

@router.post("/login")
def login(form_data:OAuth2PasswordRequestForm=Depends() ,db:Session=Depends(get_db)):

    user=db.query(User).filter(User.email==form_data.username).first()

    if not user or not verify_password(form_data.password , user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED , 
            detail="wrong password or email doesnt exist"
        )
    access_token=create_access_token(data={"sub":str(user.id)})

    return {"access_token":access_token}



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

@router.get("/me")
def get_me(get_current_user:str=Depends(get_current_user), db: Session = Depends(get_db)):
    # For testing only — returns the first user in the database
    user = db.query(User).first()
    if not user:
        raise HTTPException(status_code=404, detail="No user found")
    return {
        "id": user.id,
        "email": user.email,
        "full_name": user.full_name
    }

@router.get("/vue")
def voir(protect_endpoint:str=Depends(get_current_user)):

    return {"message":"voir les gens"}
