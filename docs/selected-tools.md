# AI StudyMate - Selected Tools and Technologies

## 1. Programming Language
- Python: Main programming language for backend development, PDF processing, AI integration, and application logic.

## 2. Frontend
- Streamlit: To develop an interactive web interface where students can upload PDFs, ask questions, and access learning features.

## 3. Backend
- FastAPI: To handle API requests, PDF uploads, and backend operations.
- Uvicorn: To run the FastAPI application.

## 4. PDF Processing
- PyPDF: To extract text from PDF documents page by page.
- Reason: Basic PDF extraction has already been implemented and tested successfully.

## 5. Embedding Model
- Sentence Transformers: To convert document chunks and user queries into numerical embeddings for semantic search.

## 6. Vector Database
- FAISS: To store and search document embeddings efficiently.

## 7. LLM Integration
- LLM API: To generate document-based answers, explanations, summaries, quizzes, and flashcards.
- Provider: To be finalized based on availability and project requirements.

## 8. Database
- SQLite: To store quiz scores, learning progress, and weak-topic information.

## 9. Development Tools
- Visual Studio Code: Code editor.
- Git and GitHub: Version control and project repository.
- Python Virtual Environment: Dependency management.

## 10. Current Implementation Status

### Implemented and Tested
- FastAPI backend setup.
- Health-check API.
- PDF upload endpoint.
- Page-wise PDF text extraction.

### Planned for Development
- Streamlit web interface.
- Text chunking and embeddings.
- FAISS vector search.
- LLM-based question answering.
- Summaries, quizzes, and flashcards.
- SQLite progress tracking.

**Note:** The selected stack is the proposed development plan. Planned components have not yet been implemented.