
import os
import shutil
from document_processor import extract_text
from fastapi import FastAPI, UploadFile, File, HTTPException
from sqlalchemy.orm import Session

from database import SessionLocal
from models import Document

app = FastAPI(title="AI Document Assistant")

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@app.get("/")
def home():
    return {"message": "AI Document Assistant API is running!"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/upload")
def upload_document(file: UploadFile = File(...)):
    allowed_extensions = [".pdf", ".txt", ".docx"]

    extension = os.path.splitext(file.filename)[1].lower()

    if extension not in allowed_extensions:
        raise HTTPException(
            status_code=400,
            detail="Only PDF, TXT and DOCX files are allowed"
        )

    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    db: Session = SessionLocal()

    try:
        content = extract_text(file_path, file.filename)
        document = Document(
            filename=file.filename,
            file_path=file_path,
            content = content
        )

        db.add(document)
        db.commit()
        db.refresh(document)

        return {
            "message": "Document uploaded successfully!",
            "document_id": document.id,
            "filename": document.filename
        }

    finally:
        db.close()
        file.file.close()
