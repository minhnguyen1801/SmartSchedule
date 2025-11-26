from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean, ForeignKey, JSON, CheckConstraint
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base

class Event(Base):
    __tablename__ = "events"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    start_time = Column(DateTime(timezone=True), nullable=False, index=True)
    end_time = Column(DateTime(timezone=True), nullable=False)
    type = Column(String(50), nullable=False)  # Work, Health, Social, Personal
    priority = Column(String(20), nullable=True)  # Low, Medium, High
    is_fixed = Column(Boolean, default=False)
    time_created = Column(DateTime(timezone = True), server_default = func.now())
    metadata_json = Column(JSON, default={})
    
    user = relationship("User", back_populates="events")

    __table_args__ = (
        CheckConstraint("type IN ('Work', 'Health', 'Social', 'Personal')", name="check_event_type"),
    )

    @property
    def duration_minutes(self):
        """Calculate duration in minutes."""
        if self.end_time and self.start_time:
            delta = self.end_time - self.start_time
            return int(delta.total_seconds() / 60)
        return 0