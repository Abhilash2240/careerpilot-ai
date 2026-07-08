from typing import Any

from pydantic import BaseModel, Field


class JobAnalysis(BaseModel):
    match_score: int = Field(..., ge=0, le=100)

    recommendation: str

    role: str

    job_type: str

    location_match: bool

    salary_match: bool

    missing_skills: list[str]

    reasons: list[str]


class AIResponse(BaseModel):
    success: bool

    data: dict[str, Any] | None = None

    error: str | None = None
    