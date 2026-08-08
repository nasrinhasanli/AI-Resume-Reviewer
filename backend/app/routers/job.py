from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.job import Job
from app.schemas.job import JobCreate

router = APIRouter()


@router.get("/jobs")
def get_jobs(db: Session = Depends(get_db)):
    jobs = db.query(Job).all()
    return jobs


@router.post("/jobs")
def create_job(job: JobCreate, db: Session = Depends(get_db)):
    new_job = Job(
        title=job.title,
        description=job.description,
        deadline=job.deadline
    )

    db.add(new_job)
    db.commit()
    db.refresh(new_job)

    return new_job

from fastapi import HTTPException
from datetime import date

@router.put("/jobs/{job_id}")
def update_job(job_id: int, job: JobCreate, db: Session = Depends(get_db)):
    existing_job = db.query(Job).filter(Job.id == job_id).first()

    if not existing_job:
        raise HTTPException(status_code=404, detail="Job not found")

    existing_job.title = job.title
    existing_job.description = job.description
    existing_job.deadline = job.deadline
    existing_job.expired = job.deadline < date.today()

    db.commit()
    db.refresh(existing_job)

    return existing_job

@router.delete("/jobs/{job_id}")
def delete_job(job_id: int, db: Session = Depends(get_db)):
    existing_job = db.query(Job).filter(Job.id == job_id).first()

    if not existing_job:
        raise HTTPException(status_code=404, detail="Job not found")

    db.delete(existing_job)
    db.commit()

    return {"message": "Job deleted successfully"}

@router.get("/expired-jobs")
def get_expired_jobs(db: Session = Depends(get_db)):
    jobs = db.query(Job).all()

    for job in jobs:
        job.expired = job.deadline < date.today()

    db.commit()

    expired_jobs = db.query(Job).filter(Job.expired == True).all()

    return expired_jobs