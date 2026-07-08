import httpx

from app.schemas.job import JobSchema
from app.services.discovery.base import BaseDiscoveryService


class GreenhouseDiscoveryService(BaseDiscoveryService):

    def __init__(self, board_token: str):
        self.board_token = board_token

    async def discover(self) -> list[JobSchema]:

        url = f"https://boards-api.greenhouse.io/v1/boards/{self.board_token}/jobs"

        async with httpx.AsyncClient(timeout=30) as client:
            response = await client.get(url)

        if response.status_code != 200:
            return []

        data = response.json()

        jobs = []

        for job in data.get("jobs", []):

            jobs.append(
                JobSchema(
                    company=self.board_token,
                    title=job["title"],
                    location=job["location"]["name"],
                    url=job["absolute_url"],
                    platform="Greenhouse",
                    description=""
                )
            )

        return jobs