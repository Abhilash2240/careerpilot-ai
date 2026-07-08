import httpx

from app.schemas.job import JobSchema
from app.services.discovery.base import BaseDiscoveryService


class LeverDiscoveryService(BaseDiscoveryService):

    def __init__(self, company: str):
        self.company = company

    async def discover(self) -> list[JobSchema]:

        url = f"https://api.lever.co/v0/postings/{self.company}?mode=json"

        jobs = []

        try:

            async with httpx.AsyncClient(timeout=20) as client:
                response = await client.get(url)

            if response.status_code != 200:
                return jobs

            data = response.json()

            for job in data:

                jobs.append(
                    JobSchema(
                        company=self.company,
                        title=job.get("text", ""),
                        location=job.get("categories", {}).get(
                            "location", ""
                        ),
                        url=job.get("hostedUrl", ""),
                        platform="Lever",
                        description="",
                    )
                )

        except Exception:
            pass

        return jobs