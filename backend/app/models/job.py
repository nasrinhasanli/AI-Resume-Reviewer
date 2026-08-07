from sqlalchemy import Column, Integer, String, Text, Date, Boolean, DateTime
from datetime import datetime

from app.database import Base


class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String, nullable=False)

    description = Column(Text, nullable=False)

    deadline = Column(Date, nullable=False)

    expired = Column(Boolean, default=False)

    created_at = Column(DateTime, default=datetime.utcnow)