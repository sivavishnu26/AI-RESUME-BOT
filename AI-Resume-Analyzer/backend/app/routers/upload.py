from fastapi import APIRouter, UploadFile, File
import shutil
import os

from app.services.pdf_reader import extract_text_from_pdf
from app.services.docx_reader import extract_text_from_docx
from app.services.skill_extractor import extract_skills
from app.services.matcher import match_resume_to_job
from app.services.scorer import calculate_score
from app.services.ai_feedback import generate_feedback

router = APIRouter()

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@router.post("/upload")
async def upload_resume(file: UploadFile = File(...)):

    allowed_extensions = [".pdf", ".docx"]

    extension = os.path.splitext(file.filename)[1].lower()

    if extension not in allowed_extensions:
        return {
            "success": False,
            "message": "Only PDF and DOCX files are allowed."
        }

    file_path = os.path.join(UPLOAD_FOLDER, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Extract text
    if extension == ".pdf":
        extracted_text = extract_text_from_pdf(file_path)
    else:
        extracted_text = extract_text_from_docx(file_path)

    # Extract skills
    skills = extract_skills(extracted_text)

    # Job skills for ATS comparison
    job_skills = [
        "Python",
        "FastAPI",
        "SQL",
        "Git",
        "REST API",
        "Machine Learning"
    ]

    # Match resume with job skills
    match_result = match_resume_to_job(skills, job_skills)

    # Calculate ATS score
    score = calculate_score(skills)

    # Generate rule-based feedback (No Gemini API)
    feedback = generate_feedback(
        extracted_text,
        score,
        match_result
    )

    return {
        "success": True,
        "filename": file.filename,
        "characters": len(extracted_text),
        "skills": skills,
        "match_result": match_result,
        "score": score,
        "feedback": feedback
    }