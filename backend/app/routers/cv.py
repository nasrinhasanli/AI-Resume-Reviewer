from fastapi import APIRouter, UploadFile, File, HTTPException, Depends
from sqlalchemy.orm import Session

import os
import shutil
import json

from app.services.parser import parse_file
from app.services.extractor import extract_resume
from app.database import get_db
from app.models.resume import Resume


router = APIRouter()

UPLOAD_DIR = "uploads"

ALLOWED_EXTENSIONS = {
    ".pdf",
    ".docx",
    ".txt",
    ".png",
    ".jpg",
    ".jpeg"
}

os.makedirs(UPLOAD_DIR, exist_ok=True)


@router.post("/upload-cv")
def upload_cv(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    file_extension = os.path.splitext(file.filename)[1].lower()

    if file_extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Unsupported file format"
        )

    file_path = os.path.join(
        UPLOAD_DIR,
        file.filename
    )

    try:
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(
                file.file,
                buffer
            )

        text = parse_file(file_path)

        if not text.strip():
            raise HTTPException(
                status_code=400,
                detail="No text could be extracted from the uploaded CV"
            )

        extracted_data = extract_resume(text)

        new_resume = Resume(
            filename=file.filename,
            parsed_data=json.dumps(
                extracted_data,
                ensure_ascii=False
            )
        )

        db.add(new_resume)
        db.commit()
        db.refresh(new_resume)

        return {
            "resume_id": new_resume.id,
            "filename": file.filename,
            "file_type": file_extension,
            "status": "uploaded",
            "text": text,
            "candidate": extracted_data
        }

    except HTTPException:
        raise

    except Exception as e:
        db.rollback()

        raise HTTPException(
            status_code=500,
            detail=f"Error processing CV: {str(e)}"
        )


@router.get("/resumes")
def get_resumes(
    db: Session = Depends(get_db)
):
    resumes = db.query(Resume).all()

    result = []

    for resume in resumes:
        result.append({
            "id": resume.id,
            "filename": resume.filename,
            "parsed_data": json.loads(
                resume.parsed_data
            ),
            "uploaded_at": resume.uploaded_at
        })

    return result

@router.get("/resumes/{resume_id}")
def get_resume(
    resume_id: int,
    db: Session = Depends(get_db)
):
    resume = db.query(Resume).filter(
        Resume.id == resume_id
    ).first()

    if not resume:
        raise HTTPException(
            status_code=404,
            detail="Resume not found"
        )

    return {
        "id": resume.id,
        "filename": resume.filename,
        "parsed_data": json.loads(
            resume.parsed_data
        ),
        "uploaded_at": resume.uploaded_at
    }


@router.delete("/resumes/{resume_id}")
def delete_resume(
    resume_id: int,
    db: Session = Depends(get_db)
):
    resume = db.query(Resume).filter(
        Resume.id == resume_id
    ).first()

    if not resume:
        raise HTTPException(
            status_code=404,
            detail="Resume not found"
        )

    db.delete(resume)
    db.commit()

    return {
        "message": "Resume deleted successfully"
    }