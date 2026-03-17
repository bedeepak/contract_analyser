from fastapi import APIRouter, UploadFile, File
import os
from app.utils.pdf_parser import extract_text_from_pdf
from app.utils.docx_parser import extract_text_from_docx

router = APIRouter()

UPLOAD_FOLDER = "uploads"

@router.post("/upload-contract")
async def upload_contract(file: UploadFile = File(...)):

    filename = file.filename
    filepath = os.path.join(UPLOAD_FOLDER, filename)

    # Save file
    with open(filepath, "wb") as buffer:
        buffer.write(await file.read())

    # Detect file type
    if filename.endswith(".pdf"):
        text = extract_text_from_pdf(filepath)

    elif filename.endswith(".docx"):
        text = extract_text_from_docx(filepath)

    else:
        return {"error": "Unsupported file format"}

    return {
        "filename": filename,
        "text_preview": text[:1000]
    }