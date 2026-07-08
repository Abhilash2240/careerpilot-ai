from app.ai import GeminiService
from app.ai.prompt_builder import PromptBuilder
from app.ai.prompts import COVER_LETTER_PROMPT
from app.profile import CareerProfile
from app.ai.config import AIConfig


class CoverLetterService:
    def __init__(self):
        self.ai = GeminiService() if AIConfig.GEMINI_API_KEY else None
        self.profile = CareerProfile().get()

    def generate_cover_letter(self, job, candidate_name: str | None = None):
        prompt = PromptBuilder.build(
            COVER_LETTER_PROMPT,
            {
                "career_profile": self.profile,
                "job": job,
                "candidate_name": candidate_name or self.profile.get("personal", {}).get("name", "Candidate"),
            },
        )

        if self.ai is None:
            return self._fallback_response(job, candidate_name)

        response = self.ai.generate(prompt)

        if not response.success:
            return self._fallback_response(job, candidate_name)

        cover_letter = response.data or {}
        return type("CoverLetterResponse", (), {
            "success": True,
            "data": cover_letter,
            "error": None,
        })()

    def _fallback_response(self, job, candidate_name: str | None = None):
        name = candidate_name or self.profile.get("personal", {}).get("name", "Candidate")
        company = job.get("company", "the company")
        title = job.get("title", "this role")
        return type("CoverLetterResponse", (), {
            "success": True,
            "data": {
                "cover_letter": f"Dear Hiring Team,\n\nI am excited to apply for the {title} role at {company}. I bring strong experience in building practical software solutions and I am eager to contribute to your team with a thoughtful, product-minded approach. I would welcome the opportunity to discuss how my background aligns with your needs.\n\nBest regards,\n{name}",
                "subject": f"Application for {title}",
            },
            "error": None,
        })()
