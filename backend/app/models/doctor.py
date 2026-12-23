from  sqlalchemy import Column , String , Integer , Float
from app.database import Base

class Doctor(Base):
    __tablename__="doctors"

    id=Column(Integer , primary_key=True , index=True)
    full_name=Column(String , nullable=False)
    speciality=Column(String , nullable=True)
    address=Column(String ,nullable=True)
    phone=Column(String, nullable=True)
    latitude=Column(Float , nullable=True)
    longitude=Column(Float , nullable=True)