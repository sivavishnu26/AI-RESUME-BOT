from fastapi import APIRouter, UploadFile, File
import shutil
import os

from app.services.pdf_reader import extract_text_from_pdf
from app.services.skill_extractor import extract_skills
from app.services.matcher import match_resume_to_job

router = APIRouter()

UPLOAD_FOLDER = "temp_uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@router.post("/compare")
async def compare_resume_job(
    resume: UploadFile = File(...),
    job: UploadFile = File(...)
):

    resume_path = os.path.join(UPLOAD_FOLDER, resume.filename)
    job_path = os.path.join(UPLOAD_FOLDER, job.filename)

    with open(resume_path, "wb") as buffer:
        shutil.copyfileobj(resume.file, buffer)

    with open(job_path, "wb") as buffer:
        shutil.copyfileobj(job.file, buffer)

    resume_text = extract_text_from_pdf(resume_path)
    job_text = extract_text_from_pdf(job_path)

    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_text)

    result = match_resume_to_job(resume_skills, job_skills)

    return {
        "resume_skills": resume_skills,
        "job_skills": job_skills,
        "result": result
    }