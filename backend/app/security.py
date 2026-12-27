from passlib.context import CryptContext
from datetime import datetime , timedelta , timezone
from app.config import settings
from jose import jwt

pass_context=CryptContext(schemes=["bcrypt"] , deprecated="auto")


def hashing_password(password:str):


    return pass_context.hash(password)


def verify_password(plain_password:str , hashing_password:str):

    return pass_context.verify(plain_password , hashing_password)


def create_access_token(data:dict):
    to_encode= data.copy()
    expire= datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"expire":expire})
    encode_jwt=jwt.decode(to_encode , settings.SECRET_KEY , algorithms=settings.ALGORITHM )

    return encode_jwt