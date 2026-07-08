from sqlalchemy.orm import Session

from app.models.job import Job
from app.models.job_analysis import JobAnalysis


class ApplicationTrackerService:
    def __init__(self, db: Session):
        self.db = db

    def get_application_summary(self):
        jobs = self.db.query(Job).count()
        analyses = self.db.query(JobAnalysis).count()
        return {
            "total_jobs": jobs,
            "analyzed_jobs": analyses,
            "pending_review": analyses,
            "applied": 0,
            "interviewing": 0,
            "rejected": 0,
        }
