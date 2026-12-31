from sqlalchemy import Column, Integer, String, Float, Boolean, ForeignKey, DateTime
from datetime import datetime, timezone
from app.database import Base

class Visit(Base):
    __tablename__ = "visits"

    id = Column(Integer, primary_key=True, index=True)
    organization_id = Column(Integer, ForeignKey("organizations.id"), nullable=False)
    delegate_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    target_id = Column(Integer, ForeignKey("healthcare_targets.id"), nullable=False)

    status = Column(String, default="planned")  # planned, in_progress, completed
    planned_at = Column(DateTime, nullable=True)
    started_at = Column(DateTime, nullable=True)
    completed_at = Column(DateTime, nullable=True)

    checkin_lat = Column(Float, nullable=True)
    checkin_lng = Column(Float, nullable=True)
    distance_meters = Column(Float, nullable=True)
    is_gps_valid = Column(Boolean, default=False)

    notes = Column(String, nullable=True)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))