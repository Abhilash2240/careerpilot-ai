import asyncio

from sqlalchemy.orm import Session

from app.repositories.job_analysis_repository import (
    JobAnalysisRepository,
)
from app.repositories.job_repository import JobRepository
from app.services.discovery.manager import DiscoveryManager
from app.services.filter.filter_service import FilterService


class DiscoveryService:

    def __init__(self, db: Session):

        self.repository = JobRepository(db)

        self.analysis_repository = JobAnalysisRepository(db)

        self.filter_service = FilterService()

        self.manager = DiscoveryManager()

    async def discover(self):

        # ----------------------------------------
        # Clear previous discovery (MVP)
        # ----------------------------------------
        self.analysis_repository.delete_all()

        self.repository.delete_all()

        tasks = [
            service.discover()
            for service in self.manager.get_services()
        ]

        results = await asyncio.gather(
            *tasks,
            return_exceptions=True,
        )

        jobs = []

        for result in results:

            if not isinstance(result, list):
                continue

            filtered_jobs = self.filter_service.filter_jobs(
                result
            )

            for job in filtered_jobs:

                if not self.repository.exists(job.url):

                    self.repository.create(job)

                jobs.append(job)

        return jobs

    def get_jobs(
        self,
        page: int = 1,
        limit: int = 20,
    ):

        return self.repository.get_all(
            page,
            limit,
        )

    def filter_jobs(
        self,
        page: int = 1,
        limit: int = 20,
    ):

        data = self.repository.get_all(
            page,
            limit,
        )

        data["jobs"] = self.filter_service.filter_jobs(
            data["jobs"]
        )

        return data