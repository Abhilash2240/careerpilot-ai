from sqlalchemy.orm import Session

from app.repositories.job_analysis_repository import (
    JobAnalysisRepository,
)


class RecommendationService:

    def __init__(self, db: Session):

        self.repository = JobAnalysisRepository(db)

    def get_recommendations(self):

        analyses = self.repository.get_recommended()

        jobs = []

        for analysis in analyses:

            job = analysis.job

            jobs.append(
                {
                    "job_id": job.id,
                    "company": job.company,
                    "title": job.title,
                    "location": job.location,
                    "platform": job.platform,
                    "match_score": analysis.match_score,
                    "recommendation": analysis.recommendation,
                    "role": analysis.role,
                    "job_type": analysis.job_type,
                }
            )

        return jobs