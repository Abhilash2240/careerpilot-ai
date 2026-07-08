import json


class PromptBuilder:

    @staticmethod
    def build(
        system_prompt: str,
        data: dict,
    ) -> str:

        return f"""
{system_prompt}

INPUT

{json.dumps(data, indent=2)}

Respond ONLY with valid JSON.
"""