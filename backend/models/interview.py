from sqlalchemy import Column, Integer, String, DateTime, Boolean, Enum, ForeignKey, Text
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from db.base import Base
import enum



class interview(str,enum.Enum):
    phone = "phone"
    video = "video"
    onsite = "onsite"
    other = "other"

class round_type(str,enum.Enum):
    screening = "screening"
    technical = "technical"
    hr = "hr"
    final = "final"
    other = "other"

class outcome_type(str,enum.Enum):
    pending = "pending"
    passed = "passed"
    failed = "failed"
    offer = "offer"
    rejected = "rejected"


class Interview(Base):
    __tablename__ = 'interviews'

    id = Column(Integer, primary_key=True, index=True)
    application_id = Column(Integer, ForeignKey("applications.id"), nullable=False)
    round = Column(Enum(round_type), nullable=False)
    interview_type = Column(Enum(interview), nullable=False)
    scheduled_at = Column(DateTime, nullable=False)
    notes = Column(Text, nullable=True)
    outcome = Column(Enum(outcome_type), default=outcome_type.pending, nullable=False)
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    updated_at = Column(DateTime, default=datetime.now(timezone.utc), onupdate=datetime.now(timezone.utc))

    application = relationship("Application", back_populates="interviews")