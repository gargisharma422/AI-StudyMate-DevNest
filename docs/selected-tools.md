# AI StudyMate – Selected Tools and Technologies

## 1. Programming Language
**Python**

Python is used for backend development, PDF processing, document handling, and future AI integration.

## 2. Backend Framework
**FastAPI**

FastAPI is used to build REST APIs for PDF uploads, document processing, and future AI-powered features.

## 3. API Server
**Uvicorn**

Uvicorn runs the FastAPI application locally and serves API requests.

## 4. PDF Processing
**PyPDF**

PyPDF is used to read PDF documents and extract text page by page.

## 5. File Upload Handling
**Python Multipart**

This package supports uploading PDF files through API endpoints.

## 6. Data Validation
**Pydantic**

Pydantic is used for validating structured data and API request/response models.

## 7. Environment Configuration
**Python Dotenv**

Python Dotenv will help manage environment variables and configuration securely.

## 8. Database (Planned)
**SQLite**

SQLite is planned for storing quiz scores, learning progress, and weak-topic information.

## 9. Frontend (To Be Finalized)
A web-based frontend will be developed to provide students with an interface for uploading documents and accessing learning features.

## 10. AI Integration (Planned)
An LLM-based solution will be selected for document-based question answering, explanations, summaries, quizzes, and flashcards.

## 11. Development Tools
- Visual Studio Code – Code editor.
- Git and GitHub – Version control and project hosting.
- FastAPI Swagger UI – API testing and documentation.

## 12. Current Implementation Status

| Tool | Purpose | Status |
|---|---|---|
| Python | Programming | Selected |
| FastAPI | Backend | Implemented |
| Uvicorn | API server | Working |
| PyPDF | PDF extraction | Tested |
| SQLite | Data storage | Planned |
| Frontend | Website interface | To be finalized |
| LLM | AI features | To be finalized |

## 13. Security Considerations
- API keys must not be uploaded to GitHub.
- Sensitive configuration will be stored in environment variables.
- A `.env` file will be excluded from version control.
-