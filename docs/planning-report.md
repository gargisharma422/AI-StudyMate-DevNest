# AI StudyMate
## Project Planning Report

**Project Type:** Individual  
**Project Domain:** Generative AI  
**Project:** Document Q&A and Learning Companion  
**Development Duration:** 30 Days

---

# 1. Problem and Scope

## 1.1 Problem Statement

Students often face difficulties understanding lengthy PDF study materials, finding specific information, preparing revision notes, and evaluating their knowledge.

AI StudyMate aims to solve these problems through an AI-powered learning application that allows students to upload study PDFs, ask questions, receive document-based answers, generate summaries, and practice quizzes.

## 1.2 Target Users

- College and university students.
- Students preparing for examinations.
- Learners who study using PDF notes and documents.

## 1.3 Project Objectives

- Make PDF-based learning easier.
- Provide answers based on uploaded study material.
- Help students understand difficult topics.
- Support revision through quizzes and flashcards.
- Track quiz performance and identify weak topics.

## 1.4 Planned Features

1. PDF upload and text extraction.
2. Document chunking and semantic search.
3. Question answering with file name and page references.
4. Simple explanations and topic summaries.
5. Automatic quiz and flashcard generation.
6. Progress tracking and weak-topic identification.

## 1.5 Expected Outputs

A web-based AI learning application that provides document-grounded answers, summaries, quizzes, flashcards, and learning progress information.

---

# 2. Tools and Technologies

| Component | Technology |
|---|---|
| Programming Language | Python |
| Web Interface | Streamlit |
| PDF Processing | PyMuPDF |
| Embedding Model | Sentence Transformers |
| Vector Database | ChromaDB |
| AI Response Generation | LLM API (provider to be finalized) |
| Progress Database | SQLite |
| Code Editor | VS Code |
| Version Control | Git and GitHub |

## Reasons for Selection

- **Python:** Suitable for AI, document processing, and backend development.
- **Streamlit:** Helps create an interactive web interface.
- **PyMuPDF:** Extracts text and page numbers from PDF files.
- **Sentence Transformers:** Converts text into embeddings for semantic search.
- **ChromaDB:** Stores embeddings and document metadata for retrieval.
- **LLM API:** Generates answers, explanations, summaries, and quizzes.
- **SQLite:** Stores quiz scores and learning progress.
- **GitHub:** Maintains project code and documentation.

The LLM provider will be finalized after evaluating API availability and project requirements.

---

# 3. Approach and System Architecture

## 3.1 Development Approach

The project will be developed in the following stages:

1. Build the web interface for PDF uploads.
2. Extract text and page numbers from uploaded PDFs.
3. Divide extracted text into meaningful chunks.
4. Generate embeddings using Sentence Transformers.
5. Store embeddings and metadata in ChromaDB.
6. Retrieve relevant document chunks for student questions.
7. Pass retrieved context to the LLM for grounded answers.
8. Develop summaries, explanations, quizzes, and flashcards.
9. Store quiz scores and weak topics using SQLite.
10. Test the complete application and improve accuracy.

## 3.2 System Architecture

Student Interface (Streamlit)
        |
        v
PDF Upload
        |
        v
PDF Text Extraction (PyMuPDF)
        |
        v
Text Chunking
        |
        v
Embedding Generation
(Sentence Transformers)
        |
        v
Vector Storage (ChromaDB)
        |
        v
Relevant Information Retrieval
        |
        v
LLM API
        |
        v
Learning Features
- Document-based Q&A
- Explanations and Summaries
- Quizzes
- Flashcards
        |
        v
Progress Tracking (SQLite)

The system will use retrieved document content to generate answers and provide source references.

---

# 4. Data and Testing Plan

## 4.1 Data Sources

The project will use sample educational PDFs, study notes, and publicly available learning materials for testing.

Only suitable study documents will be used during initial testing.

## 4.2 Testing Strategy

The following tests will be performed:

1. **PDF Extraction Test:** Verify that text and page numbers are extracted correctly.
2. **Retrieval Test:** Check whether relevant document sections are retrieved for student questions.
3. **Answer Accuracy Test:** Compare generated answers with the uploaded PDF content.
4. **Source Citation Test:** Verify filename and page references.
5. **Quiz Quality Test:** Check whether generated questions and answers are relevant to the document.
6. **Unsupported Question Test:** Ask questions whose answers are absent from the PDF and verify that the system responds that the information is not available.
7. **Progress Tracking Test:** Verify that quiz scores and weak-topic information are stored correctly.

## 4.3 Expected Testing Outcome

The application should provide relevant, accurate, and document-grounded responses. It should avoid generating unsupported information.

---

# 5. Team and Timeline

## 5.1 Team Structure

**Project Type:** Individual Project

All project responsibilities will be handled by the individual developer.

Responsibilities include:
- Project planning and research.
- Interface development.
- PDF processing and retrieval implementation.
- AI integration.
- Database development.
- Testing and documentation.
- GitHub maintenance and final demonstration.

## 5.2 Development Timeline

| Week | Planned Activities |
|---|---|
| Week 1 | Project setup, interface, and PDF processing |
| Week 2 | Text chunking, embeddings, vector storage, and retrieval |
| Week 3 | LLM integration, Q&A, summaries, quizzes, and flashcards |
| Week 4 | SQLite progress tracking, testing, improvements, and final demonstration |

## 5.3 Expected Challenges

- Extracting accurate text from different PDF formats.
- Retrieving the most relevant document information.
- Reducing incorrect or unsupported AI answers.
- Maintaining accurate page references.
- Integrating AI services within available API limits.

---

# 6. Current Project Status

The initial GitHub repository and project structure have been created.

A preliminary FastAPI backend prototype has been implemented and tested. Basic health checking and PDF text extraction have been verified.

The final proposed technology stack and remaining application modules are planned for implementation after the first project review.
- The health-check API has been tested successfully.
- PDF upload and page-wise text extraction have been implemented and tested successfully.
- Project documentation and the architecture diagram have been prepared.
- Advanced AI features such as embeddings, vector search, LLM-based Q&A, quizzes, and progress tracking are planned for the next development phases.gi

---

# 7. Expected Final Deliverables

- Working AI StudyMate web application.
- PDF upload and processing functionality.
- Document-grounded question answering.
- Summaries, quizzes, and flashcards.
- Learning progress tracking.
- GitHub repository with source code.
- Setup instructions and project documentation.
- Architecture diagram and testing report.
- Short project demonstration video.
-