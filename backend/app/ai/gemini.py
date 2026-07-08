import json


from google import genai

from app.ai.config import AIConfig
from app.ai.models import AIResponse


class GeminiService:

    def __init__(self):

        self.client = genai.Client(
            api_key=AIConfig.GEMINI_API_KEY
        )

        self.model = AIConfig.MODEL_NAME

    def generate(
        self,
        prompt: str,
    ) -> AIResponse:

        try:

            response = self.client.models.generate_content(
                model=self.model,
                contents=prompt,
            )

            text = (response.text or "").strip()

            print("\n========== GEMINI RESPONSE ==========")
            print(text)
            print("=====================================\n")

            text = (response.text or "").strip()

            if text.startswith("```json"):
                text = text.replace("```json", "").replace("```", "").strip()

            elif text.startswith("```"):
                text = text.replace("```", "").strip()

            data = json.loads(text)

            return AIResponse(
                success=True,
                data=data,
            )

        except Exception as e:

            return AIResponse(
                success=False,
                error=str(e),
            )