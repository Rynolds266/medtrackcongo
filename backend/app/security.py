from passlib.context import CryptContext
from datetime import datetime , timedelta , timezone
from app.config import settings
from jose import jwt , JWTError
from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends , HTTPException , status
from app.config import settings

Oauth_scheme=OAuth2PasswordBearer(tokenUrl="/auth/login")

pass_context=CryptContext(schemes=["bcrypt"] , deprecated="auto")


def hashing_password(password:str):


    return pass_context.hash(password)


def verify_password(plain_password:str , hashing_password:str):

    return pass_context.verify(plain_password , hashing_password)


def create_access_token(data:dict):
    to_encode= data.copy()
    expire= datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp":expire})
    encode_jwt=jwt.encode(to_encode , settings.SECRET_KEY , algorithm=settings.ALGORITHM )

    return encode_jwt


def get_current_user(token:str=Depends(Oauth_scheme)):
    
    raise_token_excetion=HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED ,
        detail="NOT AUTHORIZED",
        headers={"WWW-Authenticate": "Bearer"}
    )

    try:
         payload=jwt.decode(token , settings.SECRET_KEY , algorithms=[settings.ALGORITHM])
       
         get_user_id:str=payload.get("sub")
         if get_user_id is None:
             raise raise_token_excetion
    except JWTError:
            
            raise raise_token_excetion

    return int(get_user_id)