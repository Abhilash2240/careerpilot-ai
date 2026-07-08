import json
from pathlib import Path


class CareerProfile:

    def __init__(self):

        profile_path = (
            Path(__file__)
            .parent
            / "profile.json"
        )

        with open(profile_path, "r", encoding="utf-8") as file:
            self.data = json.load(file)

    def get(self):

        return self.data