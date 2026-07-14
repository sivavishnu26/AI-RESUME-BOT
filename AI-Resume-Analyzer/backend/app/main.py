from fastapi import FastAPI
from app.routers import upload

app = FastAPI(
    title="AI Resume Analyzer API",
    version="1.0.0"
)

app.include_router(upload.router)

@app.get("/")
def home():
    return {
        "message": "Welcome to AI Resume Analyzer",
        "status": "Running"
    }