from fastapi import FastAPI

from app.database import engine, Base
from app.models.job import Job
from app.routers.job import router as job_router
from app.routers.cv import router as cv_router
from app.models.resume import Resume

Base.metadata.create_all(bind=engine)

app = FastAPI(title="AI Resume Reviewer")

app.include_router(job_router)
app.include_router(cv_router)


@app.get("/")
def home():
    return {"message": "API is running"}