from app.services.resume.resume_service import ResumeTailoringService


def test_tailor_resume_returns_structured_output():
    service = ResumeTailoringService()
    job = {
        "company": "Contoso",
        "title": "Python Engineer",
        "location": "Hyderabad",
        "description": "Need Python, FastAPI, SQL, Docker",
    }

    response = service.tailor_resume(job, resume_text="Abhilash\nPython Developer")

    assert response.success is True
    assert response.data is not None
    assert "tailored_resume" in response.data
