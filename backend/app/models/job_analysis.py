from sqlalchemy import Boolean, Column, ForeignKey, Integer, String, Text
from sqlalchemy.orm import relationship

from app.db.base import Base


class JobAnalysis(Base):
    __tablename__ = "job_analysis"

    id = Column(Integer, primary_key=True, index=True)

    job_id = Column(Integer, ForeignKey("jobs.id"))

    match_score = Column(Integer)

    recommendation = Column(String)

    role = Column(String)

    job_type = Column(String)      # <-- Add this

    location_match = Column(Boolean)

    salary_match = Column(Boolean)

    missing_skills = Column(Text)

    reasons = Column(Text)

    job = relationship("Job")