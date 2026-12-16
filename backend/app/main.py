"""
AI StudyMate - Main Backend Application

Initializes the FastAPI application and provides
basic API endpoints.
"""

from fastapi import FastAPI

# Initialize FastAPI application
app = FastAPI(
    title="AI StudyMate",
    description="Document-based AI Study Assistant",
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
