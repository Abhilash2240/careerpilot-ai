from sqlalchemy import Column, Integer, String, Text

from app.db.base import Base


class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True, index=True)

    company = Column(String, index=True)

    title = Column(String, index=True)

    location = Column(String, index=True)

    url = Column(String, unique=True)

    platform = Column(String)

    description = Column(Text)