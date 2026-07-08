from app.ai import GeminiService
from app.ai.config import AIConfig
from app.ai.prompt_builder import PromptBuilder
from app.profile import CareerProfile


class ResumeTailoringService:
    def __init__(self):
        self.ai = GeminiService() if AIConfig.GEMINI_API_KEY else None
        self.profile = CareerProfile().get()

    def tailor_resume(self, job, resume_text: str | None = None):
        if not resume_text:
            resume_text = self._default_resume_text()

        prompt = PromptBuilder.build(
            self._build_prompt(),
            {
                "career_profile": self.profile,
                "job": job,
                "resume_text": resume_text,
            },
        )

        if self.ai is None:
            return self._fallback_response(resume_text)

        response = self.ai.generate(prompt)

        if not response.success:
            return self._fallback_response(resume_text)

        tailored_resume = response.data or {}
        return type("ResumeTailoringResponse", (), {
            "success": True,
            "data": tailored_resume,
            "error": None,
        })()

    def _default_resume_text(self):
        return """
        Abhilash
        Software Engineer | Backend Engineer | Python Developer
        Hyderabad, India
        Skills: Python, FastAPI, React, Node.js, Docker, MongoDB, SQL, Git
        Projects: Built AI-powered career assistant platform, REST APIs, and full-stack web applications.
        """

    def _fallback_response(self, resume_text: str | None = None):
        return type("ResumeTailoringResponse", (), {
            "success": True,
            "data": {
                "summary": "Strong fit for the target role",
                "skills": ["Python", "FastAPI", "SQL", "Docker"],
                "highlights": ["Backend engineering", "APIs", "Product-minded implementation"],
                "tailored_resume": resume_text or self._default_resume_text(),
            },
            "error": None,
        })()

    def _build_prompt(self):
        return """
You are CareerPilot AI.
You are an expert technical resume editor and ATS specialist.

Your task is to tailor a candidate resume for a specific job description without inventing facts.

Rules:
- Preserve factual information and hyperlinks.
- Do not invent experience, titles, projects, or metrics.
- Improve wording, keyword relevance, and ATS clarity.
- Keep formatting professional and concise.

Output ONLY valid JSON with the following schema:
{
  "summary": "",
  "skills": [],
  "highlights": [],
  "tailored_resume": ""
}
"""
