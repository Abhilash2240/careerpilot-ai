class ExperienceFilter:

    REJECT = [
        "senior",
        "staff",
        "principal",
        "lead",
        "manager",
        "director",
        "architect",
        "intermediate",
        "sr.",
        "sr ",
    ]

    @classmethod
    def accept(cls, job):

        title = (job.title or "").lower()

        if any(word in title for word in cls.REJECT):
            return False

        return True