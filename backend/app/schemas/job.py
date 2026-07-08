from pydantic import BaseModel


class JobSchema(BaseModel):
    company: str
    title: str
    location: str
    url: str
    platform: str
    description: str | None = None