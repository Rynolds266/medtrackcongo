from pydantic import BaseModel , EmailStr

class UserCreate(BaseModel):
    id:int
    email:EmailStr
    passowrd:str
    full_name:str


class UserOut(BaseModel):
    id:int
    email:EmailStr
    full_name:str

    class  Config():
        from_attributes=True
