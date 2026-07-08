from app.profile import CareerProfile


class LocationMatcher:

    def __init__(self):

        profile = CareerProfile().get()

        self.preferred_locations = [
            location.lower()
            for location in profile["career"]["locations"]
        ]

    def matches(
        self,
        job_location: str | None,
    ) -> bool:

        if not job_location:
            return False

        location = job_location.lower().strip()

        # ----------------------------------------
        # Preferred Indian cities
        # ----------------------------------------
        for city in self.preferred_locations:

            if city in location:
                return True

        # ----------------------------------------
        # India jobs
        # ----------------------------------------
        if "india" in location:
            return True

        # ----------------------------------------
        # Remote jobs only if India is mentioned
        # ----------------------------------------
        if (
            "remote" in location
            and "india" in location
        ):
            return True

        if "anywhere in india" in location:
            return True

        return False