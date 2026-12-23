from sqlalchemy import Column , Integer , String , ForeignKey , Float , DateTime
from sqlalchemy.orm import relationship
from datetime import datetime , timezone
from app.database import Base

class Visit(Base):
    __tablename__="visits"

    id=Column(Integer , primary_key=True , index=True)
    delegate_id=Column(Integer,ForeignKey("users.id") ,nullable=False)
    doctor_id = Column(Integer , ForeignKey("doctors.id") , nullable=False)
    latitude= Column (Float , nullable=False)
    longitude = Column (Float , nullable=False)
    status = Column (String , default="in_progess")
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))