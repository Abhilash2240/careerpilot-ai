from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.db.base import Base
from app.models.job import Job
from app.models.job_analysis import JobAnalysis
from app.services.dashboard.dashboard_service import DashboardService


def test_dashboard_service_returns_summary_counts():
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(bind=engine)
    SessionLocal = sessionmaker(bind=engine)

    db = SessionLocal()

    try:
        db.add_all(
            [
                Job(
                    company="Contoso",
                    title="Python Engineer",
                    location="Hyderabad",
                    url="https://example.com/1",
                    platform="Greenhouse",
                    description="Python role",
                ),
                Job(
                    company="Northwind",
                    title="Backend Engineer",
                    location="Remote India",
                    url="https://example.com/2",
                    platform="Lever",
                    description="Backend role",
                ),
            ]
        )
        db.commit()

        jobs = db.query(Job).all()
        db.add_all(
            [
                JobAnalysis(
                    job_id=jobs[0].id,
                    match_score=92,
                    recommendation="APPLY",
                    role="Backend Engineer",
                    job_type="Full Time",
                    location_match=True,
                    salary_match=True,
                    missing_skills="Python",
                    reasons="Strong fit",
                ),
                JobAnalysis(
                    job_id=jobs[1].id,
                    match_score=75,
                    recommendation="MAYBE",
                    role="Backend Engineer",
                    job_type="Full Time",
                    location_match=True,
                    salary_match=False,
                    missing_skills="FastAPI",
                    reasons="Good match",
                ),
            ]
        )
        db.commit()

        service = DashboardService(db)
        dashboard = service.get_dashboard()

        assert dashboard["jobs_found"] == 2
        assert dashboard["jobs_analyzed"] == 2
        assert dashboard["recommended_jobs"] == 2
        assert dashboard["companies"] == 2
        assert dashboard["skills_missing_count"] == 2
        assert dashboard["application_status"]["pending_review"] == 2
    finally:
        db.close()
