from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.services.analysis.analysis_service import AnalysisService
from app.services.application.application_service import ApplicationTrackerService
from app.services.cover_letter.cover_letter_service import CoverLetterService
from app.services.dashboard.dashboard_service import DashboardService
from app.services.discovery.service import DiscoveryService
from app.services.recommendation.recommendation_service import (
    RecommendationService,
)
from app.services.resume.resume_service import ResumeTailoringService

router = APIRouter(
    prefix="/jobs",
    tags=["Jobs"],
)


@router.get("/discover")
async def discover_jobs(
    db: Session = Depends(get_db),
):
    service = DiscoveryService(db)

    jobs = await service.discover()

    return {
        "message": "Job discovery completed",
        "jobs_found": len(jobs),
    }


@router.get("/")
async def get_jobs(
    page: int = Query(1, ge=1),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
):
    service = DiscoveryService(db)

    return service.get_jobs(
        page=page,
        limit=limit,
    )


@router.get("/filter")
async def filter_jobs(
    page: int = Query(1, ge=1),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
):
    service = DiscoveryService(db)

    return service.filter_jobs(
        page=page,
        limit=limit,
    )


@router.post("/analyze/{job_id}")
async def analyze_job(
    job_id: int,
    db: Session = Depends(get_db),
):

    service = AnalysisService(db)

    response = service.analyze_job(job_id)

    if response is None:
        raise HTTPException(
            status_code=404,
            detail="Job not found",
        )

    if hasattr(response, "success"):

        if not response.success:
            raise HTTPException(
                status_code=500,
                detail=response.error,
            )

        return response.data

    return {
        "message": "Already analyzed",
        "cached": True,
    }


@router.post("/analyze-all")
async def analyze_all_jobs(
    db: Session = Depends(get_db),
):

    service = AnalysisService(db)

    return service.analyze_all_jobs()


@router.get("/recommended")
async def recommended_jobs(
    db: Session = Depends(get_db),
):

    service = RecommendationService(db)

    return service.get_recommendations()


@router.get("/dashboard")
async def dashboard(
    db: Session = Depends(get_db),
):
    service = DashboardService(db)

    return service.get_dashboard()


@router.post("/{job_id}/tailor-resume")
async def tailor_resume(
    job_id: int,
    db: Session = Depends(get_db),
):
    job_service = DiscoveryService(db)
    job = job_service.repository.get_by_id(job_id)

    if job is None:
        raise HTTPException(status_code=404, detail="Job not found")

    service = ResumeTailoringService()
    response = service.tailor_resume(
        {
            "company": job.company,
            "title": job.title,
            "location": job.location,
            "description": job.description,
            "platform": job.platform,
            "url": job.url,
        },
    )

    return response.data


@router.post("/{job_id}/cover-letter")
async def generate_cover_letter(
    job_id: int,
    db: Session = Depends(get_db),
):
    job_service = DiscoveryService(db)
    job = job_service.repository.get_by_id(job_id)

    if job is None:
        raise HTTPException(status_code=404, detail="Job not found")

    service = CoverLetterService()
    response = service.generate_cover_letter(
        {
            "company": job.company,
            "title": job.title,
            "location": job.location,
            "description": job.description,
            "platform": job.platform,
            "url": job.url,
        },
    )

    return response.data


@router.get("/application-summary")
async def application_summary(
    db: Session = Depends(get_db),
):
    service = ApplicationTrackerService(db)
    return service.get_application_summary()