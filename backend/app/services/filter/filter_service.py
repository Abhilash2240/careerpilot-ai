from app.services.filter.experience_filter import (
    ExperienceFilter,
)
from app.services.filter.location_filter import (
    LocationFilter,
)
from app.services.filter.skill_filter import (
    SkillFilter,
)
from app.services.filter.title_filter import (
    TitleFilter,
)


class FilterService:

    def __init__(self):

        self.skill_filter = SkillFilter()

    def is_relevant(
        self,
        job,
    ):

        if not TitleFilter.accept(job):
            return False

        if not ExperienceFilter.accept(job):
            return False

        if not LocationFilter.accept(job):
            return False

        if not self.skill_filter.accept(job):
            return False

        return True

    def filter_jobs(
        self,
        jobs,
    ):

        return [
            job
            for job in jobs
            if self.is_relevant(job)
        ]