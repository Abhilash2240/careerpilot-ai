import json

from sqlalchemy.orm import Session

from app.models.job_analysis import JobAnalysis


class JobAnalysisRepository:

    def __init__(self, db: Session):
        self.db = db

    def create(
        self,
        job_id: int,
        analysis: dict,
    ):

        existing = (
            self.db.query(JobAnalysis)
            .filter(JobAnalysis.job_id == job_id)
            .first()
        )

        if existing:
            return existing

        record = JobAnalysis(
            job_id=job_id,
            match_score=analysis["match_score"],
            recommendation=analysis["recommendation"],
            role=analysis["role"],
            job_type=analysis["job_type"],
            location_match=analysis["location_match"],
            salary_match=analysis["salary_match"],
            missing_skills=json.dumps(
                analysis["missing_skills"]
            ),
            reasons=json.dumps(
                analysis["reasons"]
            ),
        )

        self.db.add(record)
        self.db.commit()
        self.db.refresh(record)

        return record

    def get_by_job(
        self,
        job_id: int,
    ):

        return (
            self.db.query(JobAnalysis)
            .filter(JobAnalysis.job_id == job_id)
            .first()
        )

    def get_recommended(self):

        priority = {
            "APPLY": 3,
            "MAYBE": 2,
            "SKIP": 1,
        }

        analyses = (
            self.db.query(JobAnalysis)
            .all()
        )

        analyses.sort(
            key=lambda x: (
                priority.get(
                    x.recommendation,
                    0,
                ),
                x.match_score,
            ),
            reverse=True,
        )

        return analyses

    def delete_all(self):

        self.db.query(JobAnalysis).delete()
        self.db.commit()