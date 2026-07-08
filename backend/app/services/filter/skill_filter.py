from app.profile import CareerProfile


class SkillFilter:

    def __init__(self):

        profile = CareerProfile().get()

        self.skills = [
            skill.lower()
            for skill in profile["skills"]
        ]

    def accept(self, job):

        description = (
            getattr(job, "description", "") or ""
        ).lower()

        title = (job.title or "").lower()

        text = title + " " + description

        return any(
            skill in text
            for skill in self.skills
        )