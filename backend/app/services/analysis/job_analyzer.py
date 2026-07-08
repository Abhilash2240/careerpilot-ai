from app.ai import GeminiService
from app.ai.prompt_builder import PromptBuilder
from app.ai.prompts import JOB_ANALYSIS_PROMPT
from app.profile import CareerProfile


class JobAnalyzer:

    def __init__(self):
        self.ai = GeminiService()
        self.profile = CareerProfile().get()

    def analyze(
        self,
        job: dict,
    ):

        prompt = PromptBuilder.build(
            JOB_ANALYSIS_PROMPT,
            {
                "career_profile": self.profile,
                "job": job,
            },
        )

        response = self.ai.generate(prompt)

        if not response.success:
            return response

        return response