from app.core.location_matcher import LocationMatcher


class LocationFilter:

    matcher = LocationMatcher()

    @classmethod
    def accept(cls, job):

        return cls.matcher.matches(
            job.location
        )