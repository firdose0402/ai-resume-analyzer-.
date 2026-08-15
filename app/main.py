import os
import uuid
from pathlib import Path
from fastapi import FastAPI, File, UploadFile, HTTPException, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from app.config import settings
from app.resume_parser import extract_resume_text
from app.ai_analyzer import analyze_resume
from app.models import ResumeUploadResponse

app = FastAPI(title="AI Resume Analyzer", version="1.0.0")

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

Path(settings.UPLOAD_DIR).mkdir(exist_ok=True)


def validate_file(file: UploadFile) -> None:
    if file.size and file.size > settings.MAX_FILE_SIZE:
        raise HTTPException(status_code=400, detail=f"File too large. Max size: {settings.MAX_FILE_SIZE / (1024*1024)}MB")

    ext = Path(file.filename).suffix.lower()
    if ext not in settings.ALLOWED_EXTENSIONS:
        raise HTTPException(status_code=400, detail=f"Invalid file type. Allowed: {settings.ALLOWED_EXTENSIONS}")


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/api/analyze", response_model=ResumeUploadResponse)
async def analyze_resume_endpoint(file: UploadFile = File(...)):
    validate_file(file)

    file_id = str(uuid.uuid4())
    ext = Path(file.filename).suffix.lower()
    file_path = Path(settings.UPLOAD_DIR) / f"{file_id}{ext}"

    try:
        content = await file.read()
        file_path.write_bytes(content)

        resume_text = extract_resume_text(str(file_path))

        if not resume_text.strip():
            return ResumeUploadResponse(
                success=False,
                filename=file.filename,
                text_length=0,
                error="Could not extract text from file"
            )

        analysis = analyze_resume(resume_text)

        return ResumeUploadResponse(
            success=True,
            filename=file.filename,
            text_length=len(resume_text),
            analysis=analysis
        )

    except ValueError as e:
        return ResumeUploadResponse(
            success=False,
            filename=file.filename,
            text_length=0,
            error=str(e)
        )
    except Exception as e:
        return ResumeUploadResponse(
            success=False,
            filename=file.filename,
            text_length=0,
            error=f"Analysis failed: {str(e)}"
        )
    finally:
        if file_path.exists():
            file_path.unlink()


@app.get("/api/health")
async def health_check():
    return {"status": "healthy", "nvidia_configured": bool(settings.NVIDIA_API_KEY)}