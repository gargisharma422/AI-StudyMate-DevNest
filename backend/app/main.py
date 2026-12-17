"""
AI StudyMate - Main Backend Application

This module initializes the FastAPI application
and provides PDF upload and text extraction APIs.
"""

from fastapi import FastAPI, UploadFile, File, HTTPException
from pypdf import PdfReader
from io import BytesIO

# Initialize FastAPI application
app = FastAPI(
    title="AI StudyMate",
    description="AI-powered Document Q&A and Learning Companion",
    version="1.0.0"
)


# Root endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to AI StudyMate!",
        "status": "Backend is running"
    }


# Health check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


# PDF upload and text extraction endpoint
@app.post("/upload-pdf")
async def upload_pdf(file: UploadFile = File(...)):

    # Validate uploaded file type
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed."
        )

    try:
        # Read uploaded PDF content
        pdf_content = await file.read()

        # Open PDF from memory
        pdf_reader = PdfReader(BytesIO(pdf_content))

        # Extract text page by page
        extracted_pages = []

        for page_number, page in enumerate(pdf_reader.pages, start=1):
            page_text = page.extract_text() or ""

            extracted_pages.append({
                "page": page_number,
                "text": page_text
            })

        # Return extracted PDF information
        return {
            "filename": file.filename,
            "total_pages": len(pdf_reader.pages),
            "pages": extracted_pages
        }

    except Exception as error:
        raise HTTPException(
            status_code=400,
            detail=f"Could not process PDF: {str(error)}"
        )
