from sqlalchemy import Column, Integer, String, DateTime, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key = True, index = True)
    email = Column(String(255), unique = True, nullable = False, index = True)
    password = Column(String(255), nullable = False)
    time_created = Column(DateTime(timezone = True), server_default = func.now())
    preferences_json = Column(JSON, default={
        "wake_hours": {"start": "7:00", "end": "23:59"},
        "work_hours": {"start": "09:00", "end": "17:00"},
        "preferred_deep_work_times": ["morning"],
        "timezone": "UTC"
    })

    events = relationship("Event", back_populates = "user", cascade = "all, delete-orphan")
    