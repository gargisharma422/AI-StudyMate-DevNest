# AI StudyMate – System Architecture

## 1. Architecture Overview

AI StudyMate follows a modular web application architecture. It is designed to allow students to upload study documents, interact with their content, and access learning tools.

## 2. Architecture Diagram

```mermaid
flowchart TD
    A[Student / User] --> B[Web Frontend - Planned]

    B --> C[FastAPI Backend]

    C --> D[PDF Upload API]
    D --> E[PDF Text Extraction - PyPDF]

    E --> F[Page-wise Extracted Text]

    F --> G[Text Chunking - Planned]
    G --> H[Document Retrieval - Planned]

    H --> I[LLM Integration - Planned]
    I --> J[Document-based Q&A]

    I --> K[Summaries and Explanations]
    I --> L[Quiz and Flashcard Generation]

    L --> M[SQLite Database - Planned]
    M --> N[Scores and Weak Topic Tracking]
```

## 3. Main Components

### User Interface
A web interface where students will upload PDFs and access learning features. (Planned)

### Backend
FastAPI handles API requests and document processing.

### PDF Processing
PyPDF extracts text from uploaded PDF documents along with page numbers. (Implemented and tested)

### Document Retrieval
Extracted text will be divided into smaller chunks to retrieve relevant information. (Planned)

### AI Processing
An LLM integration will support document-based questions, explanations, summaries, quizzes, and flashcards. (Planned)

### Database
SQLite will store quiz scores, progress, and weak-topic information. (Planned)

## 4. Current Architecture Status

Implemented:
- FastAPI backend
- PDF upload endpoint
- Page-wise PDF text extraction
- Health check endpoint

Planned:
- Frontend website
- Text chunking and retrieval
- LLM integration
- Q&A and learning features
- SQLite database

## 5. Data Flow

1. Student uploads a PDF.
2. Backend receives the document.
3. PyPDF extracts text page by page.
4. Extracted text is prepared for future chunking and retrieval.
5. Retrieved content will be used for AI-powered learning features.
6. Quiz results and learning progress will be stored in SQLite.
