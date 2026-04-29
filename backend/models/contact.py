from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from db.base import Base

class Contact(Base):
    __tablename__ = 'contacts'

    id = Column(Integer, primary_key = True, index=True)
    application_id = Column(Integer, ForeignKey('applications.id'), nullable=False)
    name = Column(String, nullable=False)
    role = Column(String, nullable=True)
    email = Column(String, nullable=True)
    linkedin_url = Column(String, nullable=True)
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    updated_at = Column(DateTime(timezone = True), default=datetime.now(timezone.utc), onupdate=datetime.now(timezone.utc))


    application = relationship("Application", back_populates="contacts")