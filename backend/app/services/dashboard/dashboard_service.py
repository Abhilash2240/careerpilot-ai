from sqlalchemy.orm import Session

from app.models.job import Job
from app.models.job_analysis import JobAnalysis


class DashboardService:
    def __init__(self, db: Session):
        self.db = db

    def get_dashboard(self):
        jobs = self.db.query(Job).all()
        analyses = self.db.query(JobAnalysis).all()

        recommended_jobs = [analysis for analysis in analyses if analysis.recommendation in {"APPLY", "MAYBE"}]

        return {
            "jobs_found": len(jobs),
            "jobs_analyzed": len(analyses),
            "recommended_jobs": len(recommended_jobs),
            "applications": 0,
            "interviews": 0,
            "rejections": 0,
            "companies": len({job.company for job in jobs}),
            "skills_missing_count": len({skill for analysis in analyses for skill in self._split_skills(analysis.missing_skills)}),
            "resume_versions": 0,
            "application_status": {
                "pending_review": len(recommended_jobs),
                "applied": 0,
                "interviewing": 0,
            },
        }

    def _split_skills(self, value):
        if not value:
            return []
        return [skill.strip() for skill in str(value).split(",") if skill.strip()]
