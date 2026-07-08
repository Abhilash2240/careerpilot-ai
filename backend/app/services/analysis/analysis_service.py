from sqlalchemy.orm import Session

from app.repositories.job_analysis_repository import JobAnalysisRepository
from app.repositories.job_repository import JobRepository
from app.services.analysis.job_analyzer import JobAnalyzer


class AnalysisService:

    def __init__(self, db: Session):

        self.job_repository = JobRepository(db)

        self.analysis_repository = JobAnalysisRepository(db)

        self.analyzer = JobAnalyzer()

    def analyze_job(
        self,
        job_id: int,
    ):

        existing = self.analysis_repository.get_by_job(job_id)

        if existing:

            return {
                "cached": True,
                "analysis": existing,
            }

        job = self.job_repository.get_by_id(job_id)

        if job is None:
            return None

        job_data = {
            "company": job.company,
            "title": job.title,
            "location": job.location,
            "description": job.description,
            "platform": job.platform,
            "url": job.url,
        }

        response = self.analyzer.analyze(job_data)

        if not response.success:
            return response

        self.analysis_repository.create(
            job_id,
            response.data,
        )

        return response

    def analyze_all_jobs(self):

        jobs = self.job_repository.get_all_jobs()

        summary = {
            "total_jobs": len(jobs),
            "already_analyzed": 0,
            "analyzed": 0,
            "failed": 0,
        }

        print("\n==============================")
        print("CareerPilot Batch Analysis")
        print("==============================\n")

        for index, job in enumerate(jobs, start=1):

            print(
                f"[{index}/{len(jobs)}] {job.company} - {job.title}"
            )

            existing = self.analysis_repository.get_by_job(
                job.id
            )

            if existing:

                summary["already_analyzed"] += 1

                print("   ✓ Cached")

                continue

            response = self.analyze_job(job.id)

            if response is None:

                summary["failed"] += 1

                print("   ✗ Job not found")

                continue

            if hasattr(response, "success"):

                if response.success:

                    summary["analyzed"] += 1

                    print("   ✓ Analyzed")

                else:

                    summary["failed"] += 1

                    print(
                        f"   ✗ {response.error}"
                    )

        return summary