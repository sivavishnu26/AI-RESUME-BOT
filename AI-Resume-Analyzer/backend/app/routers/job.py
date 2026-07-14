from fastapi import APIRouter, UploadFile, File
import shutil
import os

from app.services.pdf_reader import extract_text_from_pdf
from app.services.skill_extractor import extract_skills

router = APIRouter()

UPLOAD_FOLDER = "job_descriptions"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@router.post("/upload-job")
async def upload_job(file: UploadFile = File(...)):

    extension = os.path.splitext(file.filename)[1].lower()

    if extension != ".pdf":
        return {
            "success": False,
            "message": "Only PDF Job Descriptions are allowed."
        }

    file_path = os.path.join(UPLOAD_FOLDER, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    text = extract_text_from_pdf(file_path)

    skills = extract_skills(text)

    return {
        "success": True,
        "job_skills": skills,
        "characters": len(text),
        "preview": text[:500]
    }