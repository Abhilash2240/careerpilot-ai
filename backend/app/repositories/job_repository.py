from sqlalchemy.orm import Session

from app.models.job import Job
from app.schemas.job import JobSchema


class JobRepository:

    def __init__(self, db: Session):
        self.db = db

    def exists(self, url: str):
        return (
            self.db.query(Job)
            .filter(Job.url == url)
            .first()
        )

    def create(self, job: JobSchema):

        db_job = Job(
            company=job.company,
            title=job.title,
            location=job.location,
            url=job.url,
            platform=job.platform,
            description=job.description,
        )

        self.db.add(db_job)
        self.db.commit()
        self.db.refresh(db_job)

        return db_job

    def get_by_id(
        self,
        job_id: int,
    ):
        return (
            self.db.query(Job)
            .filter(Job.id == job_id)
            .first()
        )

    def get_all(
        self,
        page: int = 1,
        limit: int = 20,
    ):

        offset = (page - 1) * limit

        jobs = (
            self.db.query(Job)
            .offset(offset)
            .limit(limit)
            .all()
        )

        total = self.db.query(Job).count()

        return {
            "page": page,
            "limit": limit,
            "total": total,
            "jobs": jobs,
        }

    def get_all_jobs(self):

        return (
            self.db.query(Job)
            .order_by(Job.id)
            .all()
        )

    def delete_all(self):

        self.db.query(Job).delete()
        self.db.commit()