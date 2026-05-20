from fastapi import FastAPI, UploadFile, File, Form

from resume_parser import extract_text_from_pdf
from analyzer import analyze_resume

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Resume Analyzer API Running"}

@app.post("/analyze")
async def analyze(
    resume: UploadFile = File(...),
    job_description: str = Form(...)
):

    resume_text = extract_text_from_pdf(resume.file)

    result = analyze_resume(resume_text, job_description)

    return result