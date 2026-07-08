class TitleFilter:

    ALLOWED = [
        "software engineer",
        "backend engineer",
        "backend developer",
        "full stack engineer",
        "full stack developer",
        "fullstack engineer",
        "python developer",
        "python engineer",
        "machine learning engineer",
        "ml engineer",
        "ai engineer",
        "artificial intelligence engineer",
        "data engineer",
        "platform engineer",
        "developer",
    ]

    BLOCKED = [
        "account executive",
        "analyst",
        "audit",
        "billing",
        "customer",
        "finance",
        "sales",
        "marketing",
        "recruiter",
        "hr",
        "human resources",
        "support",
        "operations",
        "legal",
        "product manager",
        "designer",
    ]

    @classmethod
    def accept(cls, job):

        title = (job.title or "").lower()

        if any(word in title for word in cls.BLOCKED):
            return False

        if any(word in title for word in cls.ALLOWED):
            return True

        return False