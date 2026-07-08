from fastapi import FastAPI

from app.db.base import Base
from app.db.database import engine

from app.routers.jobs import router as jobs_router

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="CareerPilot AI",
    version="0.1.0",
    description="Autonomous AI Career Assistant"
)

# Register routers
app.include_router(jobs_router)


@app.get("/")
def root():
    return {
        "status": "running"
    }