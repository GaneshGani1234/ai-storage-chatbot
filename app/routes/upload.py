from fastapi import APIRouter, UploadFile, File
import shutil
import os
from pathlib import Path

from app.services.excel_service import load_excel
from app.services.vector_service import create_vectorstore

router = APIRouter()

UPLOAD_DIR = "data/uploads"

@router.post("/upload")
async def upload(file: UploadFile = File(...)):
    os.makedirs(UPLOAD_DIR, exist_ok=True)

    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    rows = load_excel(file_path)
    create_vectorstore(rows)

    return {"message": "Excel uploaded and indexed successfully"}