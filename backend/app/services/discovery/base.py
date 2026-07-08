from abc import ABC, abstractmethod

from app.schemas.job import JobSchema


class BaseDiscoveryService(ABC):
    @abstractmethod
    async def discover(self) -> list[JobSchema]:
        """
        Discover jobs from a source and return them
        in the common JobSchema format.
        """
        pass