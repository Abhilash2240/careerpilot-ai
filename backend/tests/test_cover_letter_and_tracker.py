from app.services.application.application_service import ApplicationTrackerService
from app.services.cover_letter.cover_letter_service import CoverLetterService


def test_cover_letter_service_returns_fallback_content():
    service = CoverLetterService()
    job = {"company": "Contoso", "title": "Backend Engineer"}
    response = service.generate_cover_letter(job)

    assert response.success is True
    assert response.data["cover_letter"]
    assert response.data["subject"]


def test_application_tracker_summary_returns_counts():
    class DummyQuery:
        def __init__(self, count):
            self.count_value = count

        def count(self):
            return self.count_value

    class DummyDb:
        def __init__(self):
            self.jobs_count = 2
            self.analyses_count = 1

        def query(self, model):
            if model.__name__ == "Job":
                return DummyQuery(self.jobs_count)
            return DummyQuery(self.analyses_count)

    service = ApplicationTrackerService(DummyDb())
    summary = service.get_application_summary()

    assert summary["total_jobs"] == 2
    assert summary["analyzed_jobs"] == 1
    assert summary["pending_review"] == 1
