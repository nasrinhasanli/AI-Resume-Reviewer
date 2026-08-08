from fastapi import APIRouter, UploadFile, File, HTTPException

import os
import shutil

from app.services.parser import parse_file
from app.services.extractor import extract_resume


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
def upload_cv(file: UploadFile = File(...)):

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

        return {
            "filename": file.filename,
            "file_type": file_extension,
            "status": "uploaded",
            "text": text,
            "candidate": extracted_data
        }

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error processing CV: {str(e)}"
        )