from fastapi import APIRouter, UploadFile, File
import shutil
import os

from app.services.ocr import extract_text
from app.services.parser import extract_data
from app.services.analytics import calculate_summary
from app.database import db

router = APIRouter()

UPLOAD_DIR = "uploads"

@router.post("/upload/")
async def upload_image(file: UploadFile = File(...)):
    filepath = os.path.join(UPLOAD_DIR, file.filename)

    with open(filepath, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # OCR
    text = extract_text(filepath)

    # 🔥 REGEX PARSING (reliable)
    parsed = extract_data(text)

    # Analytics
    summary = calculate_summary(parsed.get("entries", []))

    # Store in DB
    data = {
        "filename": file.filename,
        "raw_text": text,
        "parsed_data": parsed,
        "summary": summary
    }

    db.records.insert_one(data)

    return {
    "type": parsed.get("type"),
    "parsed_data": parsed,
    "summary": summary
}

from app.services.face import compare_faces


from fastapi import UploadFile, File

@router.post("/verify-user/")
async def verify_user(
    profile_image: UploadFile = File(...),
    selfie_image: UploadFile = File(...)
):
    import os, shutil
    from app.services.face import compare_faces

    profile_path = os.path.join("uploads", profile_image.filename)
    selfie_path = os.path.join("uploads", selfie_image.filename)

    # Save files
    with open(profile_path, "wb") as f:
        shutil.copyfileobj(profile_image.file, f)

    with open(selfie_path, "wb") as f:
        shutil.copyfileobj(selfie_image.file, f)

    # Compare
    result = compare_faces(profile_path, selfie_path)

    if result["match"] and result["confidence"] > 0.5:
        status = "VERIFIED ✅"
    else:
        status = "REJECTED ❌"

    return {
        "status": status,
        "match": result["match"],
        "confidence": result["confidence"]
    }